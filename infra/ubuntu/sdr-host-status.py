#!/usr/bin/env python3
"""Publish non-secret sysfs metadata; never open/claim the receiver's USB node."""
import json
import os
from pathlib import Path
import sys
import tempfile
import time


def read(path):
    try:
        return path.read_text().strip()
    except OSError:
        return None


def observe(sysfs=Path("/sys/bus/usb/devices")):
    devices = []
    for device in sysfs.glob("*"):
        vendor, product = read(device / "idVendor"), read(device / "idProduct")
        if vendor != "0bda" or product not in {"2838", "2832"}:
            continue
        drivers = sorted({p.resolve().name for p in sysfs.glob(device.name + ":*/driver")})
        devices.append({"usb_id": f"{vendor}:{product}", "product": read(device / "product"),
                        "driver": ", ".join(drivers) or None})
    return {"observed_at": time.time(), "source": "sysfs metadata only", "usb": devices}


def main():
    target = Path(sys.argv[1])
    data = observe()
    with tempfile.NamedTemporaryFile(mode="w", dir=target.parent, delete=False) as handle:
        json.dump(data, handle)
        handle.flush()
        os.fsync(handle.fileno())
        temporary = Path(handle.name)
    temporary.chmod(0o644)
    temporary.replace(target)


if __name__ == "__main__":
    main()
