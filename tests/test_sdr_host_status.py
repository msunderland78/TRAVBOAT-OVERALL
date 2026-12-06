import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("sdr_host_status", Path(__file__).parents[1] / "infra/ubuntu/sdr-host-status.py")
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


class HostStatusTest(unittest.TestCase):
    def test_only_supported_usb_metadata_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            device = root / "1-1"
            device.mkdir()
            for name, value in {"idVendor": "0bda", "idProduct": "2838", "product": "RTL2838", "serial": "PRIVATE-SERIAL"}.items():
                (device / name).write_text(value)
            interface = root / "1-1:1.0"
            interface.mkdir()
            driver = root / "drivers/dvb_usb_rtl28xxu"
            driver.mkdir(parents=True)
            (interface / "driver").symlink_to(driver)
            other = root / "2-1"
            other.mkdir()
            (other / "idVendor").write_text("ffff")
            (other / "idProduct").write_text("0001")
            result = probe.observe(root)
            self.assertEqual(len(result["usb"]), 1)
            self.assertEqual(result["usb"][0]["driver"], "dvb_usb_rtl28xxu")
            self.assertNotIn("PRIVATE-SERIAL", json.dumps(result))

    def test_missing_receiver_is_empty_not_a_claim_of_health(self):
        with tempfile.TemporaryDirectory() as temporary:
            result = probe.observe(Path(temporary))
            self.assertEqual(result["usb"], [])
            self.assertEqual(result["source"], "sysfs metadata only")

    def test_host_values_preserve_units_and_missing_observations(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "uptime").write_text("1234.56 2400.00")
            (root / "loadavg").write_text("0.25 0.5 1.25 1/200 321")
            (root / "meminfo").write_text("MemTotal: 2048 kB\nMemAvailable: 1024 kB\n")
            (root / "temp").write_text("43000")
            (root / "type").write_text("cpu-thermal")
            data = probe.host_observation(root, root)
            self.assertEqual(data["uptime_seconds"], 1234)
            self.assertEqual(data["memory_available_bytes"], 1048576)
            self.assertEqual(data["temperature_c"], 43)


if __name__ == "__main__":
    unittest.main()
