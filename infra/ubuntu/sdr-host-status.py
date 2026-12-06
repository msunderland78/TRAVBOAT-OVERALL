#!/usr/bin/env python3
"""Publish non-secret sysfs metadata; never open/claim the receiver's USB node."""
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import socket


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
                        "manufacturer": read(device / "manufacturer"),
                        "speed_mbps": read(device / "speed"),
                        "usb_port": device.name,
                        "driver": ", ".join(drivers) or None})
    return {"observed_at": time.time(), "source": "sysfs metadata only", "usb": devices}


def host_observation(proc=Path("/proc"), thermal=Path("/sys/class/thermal/thermal_zone0")):
    result = {"hostname": socket.gethostname(), "kernel": os.uname().release,
              "architecture": os.uname().machine, "cpu_count": os.cpu_count()}
    try:
        result["uptime_seconds"] = int(float((proc / "uptime").read_text().split()[0]))
        result["load_average"] = [float(v) for v in (proc / "loadavg").read_text().split()[:3]]
        memory = {}
        for line in (proc / "meminfo").read_text().splitlines():
            key, value = line.split(":", 1)
            if key in {"MemTotal", "MemAvailable"}:
                memory[key] = int(value.strip().split()[0]) * 1024
        result["memory_total_bytes"] = memory.get("MemTotal")
        result["memory_available_bytes"] = memory.get("MemAvailable")
    except (OSError, ValueError, IndexError):
        pass
    try:
        result["temperature_c"] = int((thermal / "temp").read_text()) / 1000
        result["temperature_sensor"] = read(thermal / "type")
    except (OSError, ValueError):
        pass
    return result


def main():
    target = Path(sys.argv[1])
    data = observe()
    data["host"] = host_observation()
    with tempfile.NamedTemporaryFile(mode="w", dir=target.parent, delete=False) as handle:
        json.dump(data, handle)
        handle.flush()
        os.fsync(handle.fileno())
        temporary = Path(handle.name)
    temporary.chmod(0o644)
    temporary.replace(target)


if __name__ == "__main__":
    main()
