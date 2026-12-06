#!/usr/bin/env python3
"""One reviewed BOATPI5 wired-to-Wi-Fi Netplan migration, with an independent timed rollback.

Root-only private state lives under /var/lib/travboat-network. Never pass Wi-Fi
credentials as arguments. Prepare validates a protected candidate file without
applying it. Run apply in a transient systemd service so SSH loss cannot kill it.
Confirm only after fresh remote sessions and service checks pass. Rollback also
removes the virtual bond: Netplan alone may leave virtual devices behind.
"""

import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time


CONFIG = Path('/etc/netplan')
DESTINATION = '90-travboat-network.yaml'
TIMER = 'travboat-network-rollback'
BASE = Path('/var/lib/travboat-network')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def private_write(path, data):
    temporary = path.with_name(path.name + '.tmp')
    fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def state(directory, **updates):
    path = directory / 'state.json'
    current = json.loads(path.read_text()) if path.exists() else {}
    current.update(updates, updated=time.time())
    private_write(path, json.dumps(current, indent=2) + '\n')
    return current


def execute(directory, args, *, required=True, timeout=60):
    # networkd is unprivileged and must read Netplan's generated .network and
    # .netdev files. Netplan separately protects its Wi-Fi credential output.
    result = subprocess.run(args, capture_output=True, text=True, timeout=timeout,
                            umask=0o022 if args[0] == 'netplan' else -1)
    # Netplan may echo offending configuration. Keep all command output private.
    with (directory / 'commands.jsonl').open('a') as handle:
        handle.write(json.dumps({'time': time.time(), 'args': args,
                                 'code': result.returncode, 'out': result.stdout,
                                 'err': result.stderr}) + '\n')
    if required and result.returncode:
        raise RuntimeError('Command failed; inspect protected commands.jsonl')
    return result


def verify_originals(directory, manifest):
    actual = {p.name: digest(p) for p in CONFIG.glob('*.yaml')}
    expected = {name: item['sha256'] for name, item in manifest.items()}
    if actual != expected:
        raise RuntimeError('Netplan inputs changed since preparation')
    for name, item in manifest.items():
        if Path(name).name != name or not name.endswith('.yaml'):
            raise RuntimeError('Invalid backup manifest filename')
        if digest(directory / 'originals' / name) != item['sha256']:
            raise RuntimeError('Backup checksum mismatch')


def prepare(directory, candidate):
    if directory.exists():
        raise RuntimeError('Use a new change directory')
    directory.mkdir(mode=0o700, parents=True)
    (directory / 'originals').mkdir(mode=0o700)
    for base in (Path('/run/netplan'), Path('/lib/netplan')):
        if list(base.glob('*.yaml')):
            raise RuntimeError('Additional Netplan inputs require review')
    manifest = {}
    for original in CONFIG.glob('*.yaml'):
        if original.is_symlink():
            raise RuntimeError('Symlinked Netplan input requires review')
        shutil.copy2(original, directory / 'originals' / original.name)
        manifest[original.name] = {'sha256': digest(original),
                                   'mode': original.stat().st_mode & 0o777}
    if not manifest:
        raise RuntimeError('No original configuration found')
    shutil.copyfile(candidate, directory / 'candidate.yaml')
    (directory / 'candidate.yaml').chmod(0o600)
    private_write(directory / 'manifest.json', json.dumps(manifest, indent=2))
    with tempfile.TemporaryDirectory(prefix='netplan-check-', dir=directory) as tmp:
        target = Path(tmp) / 'etc/netplan'
        target.mkdir(parents=True)
        shutil.copy2(directory / 'candidate.yaml', target / DESTINATION)
        execute(directory, ['netplan', 'generate', '--root-dir', tmp])
    state(directory, phase='prepared', candidate_sha256=digest(directory / 'candidate.yaml'))


def rollback(directory, automatic=False):
    current = json.loads((directory / 'state.json').read_text())
    if automatic and current['phase'] in ('confirmed', 'rolled-back'):
        return
    manifest = json.loads((directory / 'manifest.json').read_text())
    # Validate backups before changing working files, even after a failed apply.
    for name, item in manifest.items():
        if Path(name).name != name or digest(directory / 'originals' / name) != item['sha256']:
            raise RuntimeError('Invalid rollback backup')
    state(directory, phase='rolling-back')
    execute(directory, ['systemctl', 'disable', '--now',
                        'travboat-wifi-standby.service'], required=False)
    execute(directory, ['systemctl', 'stop', 'netplan-wpa-wlan0.service'], required=False)
    (CONFIG / DESTINATION).unlink(missing_ok=True)
    for name, item in manifest.items():
        shutil.copy2(directory / 'originals' / name, CONFIG / name)
        (CONFIG / name).chmod(item['mode'])
    execute(directory, ['netplan', 'generate'])
    execute(directory, ['networkctl', 'reload'])
    execute(directory, ['ip', 'link', 'set', 'eth0', 'up'], required=False)
    for interface in ('eth0.5', 'wlan0'):
        execute(directory, ['ip', 'link', 'set', interface, 'nomaster'], required=False)
    execute(directory, ['ip', 'link', 'delete', 'bond0'], required=False)
    execute(directory, ['ip', 'addr', 'flush', 'dev', 'wlan0'], required=False)
    execute(directory, ['netplan', 'apply'])
    execute(directory, ['systemctl', 'stop', TIMER + '.timer'], required=False)
    state(directory, phase='rolled-back')


def apply(directory):
    current = json.loads((directory / 'state.json').read_text())
    if current['phase'] != 'prepared':
        raise RuntimeError('Change is not prepared')
    manifest = json.loads((directory / 'manifest.json').read_text())
    verify_originals(directory, manifest)
    if digest(directory / 'candidate.yaml') != current['candidate_sha256']:
        raise RuntimeError('Candidate changed after validation')
    if subprocess.run(['systemctl', 'is-active', '--quiet', TIMER + '.timer']).returncode == 0:
        raise RuntimeError('A rollback timer is already armed')
    execute(directory, ['systemd-run', '--unit=' + TIMER, '--on-active=10min',
                        '--timer-property=AccuracySec=1s', '--collect',
                        '/usr/bin/python3', str(Path(__file__).resolve()),
                        'rollback', str(directory), '--automatic'])
    state(directory, phase='armed')
    try:
        for name in manifest:
            (CONFIG / name).unlink()
        shutil.copy2(directory / 'candidate.yaml', CONFIG / DESTINATION)
        execute(directory, ['netplan', 'apply'])
        state(directory, phase='applied')
    except Exception:
        rollback(directory)
        raise


def confirm(directory):
    current = json.loads((directory / 'state.json').read_text())
    if current['phase'] != 'applied':
        raise RuntimeError('Change is not awaiting confirmation')
    if digest(CONFIG / DESTINATION) != current['candidate_sha256']:
        raise RuntimeError('Installed candidate changed')
    execute(directory, ['systemctl', 'stop', TIMER + '.timer'])
    state(directory, phase='confirmed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'apply', 'confirm', 'rollback'])
    parser.add_argument('directory', type=Path)
    parser.add_argument('--candidate', type=Path)
    parser.add_argument('--automatic', action='store_true')
    args = parser.parse_args()
    if os.geteuid() != 0:
        raise SystemExit('Run on BOATPI5 as root')
    os.umask(0o077)
    directory = args.directory.resolve()
    if directory.parent != BASE or directory == BASE:
        raise SystemExit('Use a direct child of /var/lib/travboat-network')
    if args.action == 'prepare':
        if not args.candidate:
            parser.error('prepare requires --candidate')
        prepare(directory, args.candidate)
    else:
        if not directory.is_dir() or directory.stat().st_uid != 0:
            raise SystemExit('Missing root-owned change directory')
        with (directory / 'transaction.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if args.action == 'rollback':
                rollback(directory, automatic=args.automatic)
            else:
                globals()[args.action](directory)
    print('Network transaction action completed: ' + args.action)


if __name__ == '__main__':
    main()
