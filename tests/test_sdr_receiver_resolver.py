import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("resolver", Path(__file__).parents[1] / "infra/ubuntu/sdr-receiver-reconcile.py")
resolver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(resolver)


class ReceiverResolverTest(unittest.TestCase):
    def test_exact_identity_and_ambiguous_matches(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            selector = {"idVendor": "0bda", "idProduct": "2838", "serial": "fixture-only"}
            for name, product, serial in [("1-1", "2838", "fixture-only"), ("1-2", "4042", "fixture-only"), ("1-3", "2838", "different")]:
                device = root / name
                device.mkdir()
                for key, value in {"idVendor": "0bda", "idProduct": product, "serial": serial, "busnum": "1", "devnum": "2"}.items():
                    (device / key).write_text(value)
            chosen = resolver.select_device(root, selector)
            self.assertEqual(len(chosen), 1)
            self.assertEqual(chosen[0][0].name, "1-1")
            self.assertEqual(str(chosen[0][1]), "/dev/bus/usb/001/002")
            (root / "1-3/serial").write_text("fixture-only")
            self.assertEqual(len(resolver.select_device(root, selector)), 2)
            selector["serial"] = "missing"
            self.assertEqual(resolver.select_device(root, selector), [])


if __name__ == "__main__":
    unittest.main()
