#!/usr/bin/env python3
"""Script to get detailed information about a CoolLEDX device."""

import asyncio
import json
import logging
import sys
from pathlib import Path

# Add src to path so we can import coolledx
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from bleak import BleakScanner
from coolledx.client import Client

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
LOGGER = logging.getLogger(__name__)


async def scan_devices(timeout: float = 10.0) -> None:
    """
    Scan for all nearby CoolLEDX/CoolLEDM devices.

    Args:
        timeout: Scan timeout in seconds.
    """
    LOGGER.info("Scanning for CoolLEDX/CoolLEDM devices...")

    devices = await BleakScanner.discover(timeout=timeout, return_adv=True)

    coolledx_devices = []

    for device, adv_data in devices.values():
        if device.name in ("CoolLEDX", "CoolLEDM"):
            device_info = {
                "name": device.name,
                "address": device.address,
                "rssi": getattr(adv_data, "rssi", "N/A"),
            }

            # Extract manufacturer data if available
            if adv_data.manufacturer_data:
                try:
                    value = next(iter(adv_data.manufacturer_data.values()))
                    if len(value) >= 9:
                        height = value[6]
                        width = value[8]
                        device_info["dimensions"] = {
                            "width": width,
                            "height": height,
                            "pixels": width * height,
                        }
                        device_info["manufacturer_data"] = value.hex()
                except (IndexError, StopIteration):
                    pass

            coolledx_devices.append(device_info)

    if not coolledx_devices:
        LOGGER.warning("No CoolLEDX/CoolLEDM devices found in scan.")
        return

    LOGGER.info(f"Found {len(coolledx_devices)} device(s):")
    print("\n" + "=" * 70)
    for i, device in enumerate(coolledx_devices, 1):
        print(f"\nDevice {i}:")
        print(f"  Name:    {device['name']}")
        print(f"  Address: {device['address']}")
        print(f"  RSSI:    {device['rssi']} dBm")
        if "dimensions" in device:
            dims = device["dimensions"]
            print(f"  Display: {dims['width']}x{dims['height']} pixels ({dims['pixels']} total)")
        print(f"  Raw Mfg Data: {device.get('manufacturer_data', 'N/A')}")
    print("\n" + "=" * 70)


async def get_device_info(address: str | None = None, timeout: float = 10.0) -> None:
    """
    Connect to a device and get detailed information.

    Args:
        address: Optional MAC address of device. If None, connects to first device found.
        timeout: Connection timeout in seconds.
    """
    try:
        LOGGER.info("Connecting to device for detailed information...")
        if address:
            LOGGER.info(f"  Target address: {address}")

        async with Client(address=address, connection_timeout=timeout) as client:
            info = {
                "device": {
                    "name": client.ble_device.name if client.ble_device else None,
                    "address": client.ble_device.address if client.ble_device else None,
                    "rssi": getattr(client.ble_device, "rssi", "N/A") if client.ble_device else None,
                },
                "display": {
                    "width": client.width,
                    "height": client.height,
                    "pixels": client.width * client.height,
                    "aspect_ratio": f"{client.width}:{client.height}",
                },
                "communication": {
                    "characteristic_uuid": client.characteristic_uuid,
                    "connection_timeout": client.connection_timeout,
                    "command_timeout": client.command_timeout,
                },
                "hardware": {
                    "type": type(client.hardware).__name__,
                },
            }

            LOGGER.info("✓ Device information retrieved successfully!")
            print("\n" + "=" * 70)
            print("DEVICE INFORMATION")
            print("=" * 70)
            print(json.dumps(info, indent=2))
            print("=" * 70)

    except Exception as e:
        LOGGER.error(f"✗ Failed to get device info: {e}", exc_info=True)
        sys.exit(1)


async def main(
    address: str | None = None,
    timeout: float = 10.0,
    scan_only: bool = False,
) -> None:
    """
    Main function to get device information.

    Args:
        address: Optional MAC address of device.
        timeout: Connection timeout in seconds.
        scan_only: If True, only scan for devices without connecting.
    """
    if scan_only:
        await scan_devices(timeout=timeout)
    else:
        if address:
            await get_device_info(address=address, timeout=timeout)
        else:
            # First do a scan to show available devices
            await scan_devices(timeout=timeout)
            # Then connect to the first one
            LOGGER.info("\nConnecting to first device for detailed info...")
            await get_device_info(address=None, timeout=timeout)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Get information about CoolLEDX devices."
    )
    parser.add_argument(
        "-a",
        "--address",
        help="MAC address of specific device (e.g., 'XX:XX:XX:XX:XX:XX')",
        default=None,
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=10.0,
        help="Timeout in seconds (default: 10.0)",
    )
    parser.add_argument(
        "-s",
        "--scan-only",
        action="store_true",
        help="Only scan for devices without connecting",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose debug logging",
    )

    args = parser.parse_args()

    if args.verbose:
        logging.getLogger("coolledx").setLevel(logging.DEBUG)
        logging.getLogger("bleak").setLevel(logging.DEBUG)

    asyncio.run(main(address=args.address, timeout=args.timeout, scan_only=args.scan_only))
