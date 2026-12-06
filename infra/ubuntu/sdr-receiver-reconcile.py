#!/usr/bin/env python3
"""Resolve one owner-selected dongle and reconcile only its receiver container.

Root-owned configuration and fixed Compose paths; no browser-supplied commands.
No module blacklist, USB-wide mount, EEPROM write, host reboot or other-app action.
"""
import fcntl
import grp
import json
import os
from pathlib import Path
import stat
import subprocess
import tempfile
import time

SETTINGS = Path("/etc/travboat/sdr")
SYSFS = Path("/sys/bus/usb/devices")
STATUS = Path("/var/lib/travboat-sdr/host-info/receiver-access.json")


def read(path):
    try:
        return path.read_text().strip()
    except OSError:
        return None


def select_device(root, selector):
    matches = []
    for device in root.glob("*"):
        if all(read(device / key) == selector[key] for key in ("idVendor", "idProduct", "serial")):
            bus, number = read(device / "busnum"), read(device / "devnum")
            if bus and number and bus.isdecimal() and number.isdecimal():
                matches.append((device, Path(f"/dev/bus/usb/{int(bus):03d}/{int(number):03d}")))
    return matches


def write_json(path, value, mode=0o644):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as file:
        json.dump(value, file)
        file.flush()
        temp = Path(file.name)
    temp.chmod(mode)
    temp.replace(path)


def checked(args, timeout=40):
    result = subprocess.run(args, text=True, capture_output=True, timeout=timeout)
    if result.returncode:
        # Do not echo private rendered configuration or arbitrary stderr.
        raise RuntimeError("Receiver container operation failed; inspect scoped service logs.")
    return result.stdout


def container():
    result = subprocess.run(["docker", "inspect", "travboat-sdr-radio-1"], capture_output=True, text=True, timeout=5)
    return json.loads(result.stdout)[0] if result.returncode == 0 else None


def reconcile():
    selector = json.loads((SETTINGS / "receiver-selector.json").read_text())
    if selector.get("idVendor") != "0bda" or selector.get("idProduct") not in {"2832", "2838"} or not selector.get("serial"):
        raise ValueError("Invalid receiver selector")
    selected = select_device(SYSFS, selector)
    running = container()
    if len(selected) != 1:
        if running and running["State"]["Running"]:
            checked(["docker", "stop", "--time", "10", "travboat-sdr-radio-1"], timeout=15)
        return {"state": "absent" if not selected else "ambiguous", "reason": "Selected USB receiver absent." if not selected else "More than one receiver matches; none will be opened."}
    device, node = selected[0]
    info = node.stat()
    if not stat.S_ISCHR(info.st_mode) or os.major(info.st_rdev) != 189:
        raise ValueError("Resolved path is not a USB character device")
    gid = grp.getgrnam("travboat-sdr").gr_gid
    os.chown(node, 0, gid)
    os.chmod(node, 0o660)
    detached = False
    for interface in SYSFS.glob(device.name + ":*"):
        driver = interface / "driver"
        if driver.exists() and driver.resolve().name == "dvb_usb_rtl28xxu":
            (driver / "unbind").write_text(interface.name)
            detached = True
        elif driver.exists() and driver.resolve().name != "usbfs":
            return {"state": "busy", "reason": "Selected USB interface has an unexpected kernel owner; left unchanged."}
    signature = f"{node}:{info.st_ino}:{info.st_rdev}"
    stamp = SETTINGS / "receiver-device.signature"
    unhealthy = bool(running and running["State"].get("Health", {}).get("Status") == "unhealthy")
    desired = {"services": {"radio": {"devices": [f"{node}:{node}:rw"], "group_add": [str(gid)],
                                        "environment": {"SDR_DEVICE_SERIAL": selector["serial"]}}}}
    override = SETTINGS / "receiver-device.json"
    write_json(override, desired, 0o600)
    if read(stamp) != signature or not running or not running["State"]["Running"] or unhealthy or detached:
        release = None
        for line in (SETTINGS / "service.env").read_text().splitlines():
            key, _, value = line.partition("=")
            if key == "SDR_REPO_DIR":
                release = Path(value)
        if not release or not release.is_relative_to("/srv/travboat-sdr/releases"):
            raise ValueError("Invalid SDR release selector")
        args = ["docker", "compose", "--project-name", "travboat-sdr", "--env-file", str(SETTINGS / "runtime.env"),
                "-f", str(release / "deployment/compose.yaml"), "-f", str(SETTINGS / "private.yaml"),
                "-f", str(release / "deployment/compose.receiver.yaml"), "-f", str(override), "--profile", "receiver"]
        checked(args + ["up", "-d", "--no-deps", "--no-build", "--pull", "never", "--force-recreate", "radio"])
        stamp.write_text(signature)
        stamp.chmod(0o600)
    return {"state": "ready", "reason": "Exact USB device mapped to the receiver service.", "usb_port": device.name,
            "device_node": str(node), "permissions": "0660", "kernel_driver": None}


def main():
    with open("/run/lock/travboat-sdr-receiver.lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        try:
            result = reconcile()
        except Exception:
            result = {"state": "error", "reason": "Host receiver resolver failed; inspect its configuration and service."}
        write_json(STATUS, {**result, "observed_at": time.time()})


if __name__ == "__main__":
    main()
