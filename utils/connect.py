#!/usr/bin/env python3
"""Simple script to connect to a CoolLEDX device."""

import asyncio
import logging
import sys
from pathlib import Path

# Add src to path so we can import coolledx
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from coolledx.client import Client

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
LOGGER = logging.getLogger(__name__)


async def main(address: str | None = None, timeout: float = 10.0) -> None:
    """
    Connect to a CoolLEDX device and display connection info.

    Args:
        address: Optional MAC address of device (e.g., "XX:XX:XX:XX:XX:XX").
                If None, connects to first device found with name "CoolLEDX".
        timeout: Connection timeout in seconds.
    """
    try:
        LOGGER.info("Connecting to CoolLEDX device...")
        if address:
            LOGGER.info(f"  Target address: {address}")
        else:
            LOGGER.info("  Will connect to first device found with name 'CoolLEDX'")

        async with Client(address=address, connection_timeout=timeout) as client:
            LOGGER.info("✓ Successfully connected!")
            LOGGER.info(f"  Device: {client.ble_device.name if client.ble_device else 'Unknown'}")
            LOGGER.info(f"  Address: {client.ble_device.address if client.ble_device else 'Unknown'}")
            LOGGER.info(f"  Dimensions: {client.width}x{client.height} pixels")
            LOGGER.info("Connection test successful!")

    except Exception as e:
        LOGGER.error(f"✗ Failed to connect: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Connect to a CoolLEDX device and verify connectivity."
    )
    parser.add_argument(
        "-a",
        "--address",
        help="MAC address of the device (e.g., 'XX:XX:XX:XX:XX:XX')",
        default=None,
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=10.0,
        help="Connection timeout in seconds (default: 10.0)",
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

    asyncio.run(main(address=args.address, timeout=args.timeout))
