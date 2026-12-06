"""Recovery guards run against temporary files; no host network calls."""

import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from subprocess import CompletedProcess


SOURCE = Path(__file__).resolve().parents[1] / 'infra/network/boatpi5-network-migration.py'
spec = importlib.util.spec_from_file_location('bond_migration', SOURCE)
migration = importlib.util.module_from_spec(spec)
spec.loader.exec_module(migration)


class MigrationGuards(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.config = self.root / 'netplan'
        self.config.mkdir()
        self.original = self.config / 'original.yaml'
        self.original.write_text('original reviewed network\n')
        self.change = self.root / 'change'
        self.change.mkdir()
        (self.change / 'originals').mkdir()
        (self.change / 'originals' / self.original.name).write_bytes(self.original.read_bytes())
        self.manifest = {self.original.name: {'sha256': migration.digest(self.original), 'mode': 0o600}}
        (self.change / 'manifest.json').write_text(json.dumps(self.manifest))
        (self.change / 'candidate.yaml').write_text('reviewed candidate\n')
        migration.state(self.change, phase='prepared', candidate_sha256=migration.digest(self.change / 'candidate.yaml'))
        self.config_patch = patch.object(migration, 'CONFIG', self.config)
        self.config_patch.start()
        self.addCleanup(self.config_patch.stop)

    def test_changed_original_is_rejected_before_arming(self):
        self.original.write_text('another administrator changed this\n')
        with patch.object(migration, 'execute') as execute:
            with self.assertRaisesRegex(RuntimeError, 'inputs changed'):
                migration.apply(self.change)
            execute.assert_not_called()

    def test_netplan_generator_uses_networkd_readable_permissions(self):
        with patch.object(migration.subprocess, 'run', return_value=CompletedProcess([], 0, '', '')) as run:
            migration.execute(self.change, ['netplan', 'generate'])
        self.assertEqual(run.call_args.kwargs['umask'], 0o022)

    def test_changed_candidate_is_rejected_before_arming(self):
        (self.change / 'candidate.yaml').write_text('unreviewed candidate\n')
        with patch.object(migration, 'execute') as execute:
            with self.assertRaisesRegex(RuntimeError, 'Candidate changed'):
                migration.apply(self.change)
            execute.assert_not_called()

    def test_rollback_restores_files_and_removes_bond_before_apply(self):
        self.original.unlink()
        (self.config / migration.DESTINATION).write_text('applied candidate\n')
        with patch.object(migration, 'execute') as execute:
            migration.rollback(self.change)
        self.assertEqual(self.original.read_text(), 'original reviewed network\n')
        self.assertFalse((self.config / migration.DESTINATION).exists())
        calls = [call.args[1] for call in execute.call_args_list]
        self.assertLess(calls.index(['ip', 'link', 'delete', 'bond0']), calls.index(['netplan', 'apply']))
        self.assertIn(['ip', 'link', 'set', 'eth0', 'up'], calls)
        self.assertEqual(json.loads((self.change / 'state.json').read_text())['phase'], 'rolled-back')

    def test_late_automatic_rollback_does_not_undo_confirmation(self):
        migration.state(self.change, phase='confirmed')
        with patch.object(migration, 'execute') as execute:
            migration.rollback(self.change, automatic=True)
            execute.assert_not_called()

    def test_corrupt_backup_leaves_current_configuration_alone(self):
        (self.change / 'originals' / self.original.name).write_text('corrupt\n')
        with patch.object(migration, 'execute') as execute:
            with self.assertRaisesRegex(RuntimeError, 'rollback backup'):
                migration.rollback(self.change)
            execute.assert_not_called()
        self.assertEqual(self.original.read_text(), 'original reviewed network\n')
