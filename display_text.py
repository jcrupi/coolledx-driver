#!/usr/bin/env python3
"""
Simple script to display text on a CoolLEDX LED sign.

Usage:
    python display_text.py "Hello World" --color red --pattern left
    python display_text.py "Test" --color "#FF0000" --pattern static
    python display_text.py "Scroll" --color blue --pattern right --speed 128
"""

import asyncio
import logging
import sys
from pathlib import Path

# Add src to path so we can import coolledx
sys.path.insert(0, str(Path(__file__).parent / "src"))

from coolledx.client import Client
from coolledx.commands import Initialize, SetMode, SetText, SetSpeed, SetBrightness
from coolledx import Mode


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


# Mode mappings
PATTERN_MAP = {
    "static": Mode.STATIC,
    "left": Mode.LEFT,
    "right": Mode.RIGHT,
    "up": Mode.UP,
    "down": Mode.DOWN,
    "snowflake": Mode.SNOWFLAKE,
    "picture": Mode.PICTURE,
    "laser": Mode.LASER,
}


def get_pattern_help() -> str:
    """Get help text for available patterns."""
    patterns = ", ".join(PATTERN_MAP.keys())
    return f"Display pattern: {patterns}"


async def display_text(
    text: str,
    *,
    color: str = "white",
    background_color: str = "black",
    pattern: str = "static",
    speed: int = 512,
    brightness: int = -1,
    font: str = "arial",
    font_height: int = 13,
    address: str | None = None,
    device_name: str | None = None,
    connection_timeout: float = 10.0,
    connection_retries: int = 5,
) -> None:
    """
    Display text on the CoolLEDX sign.

    Args:
        text: Text to display
        color: Text color (CSS name or #RRGGBB hex)
        background_color: Background color
        pattern: Display pattern (static, left, right, up, down, snowflake, picture, laser)
        speed: Animation speed (0-255, default 512 for static)
        brightness: LED brightness (-1 to not set, 0-255 for specific brightness)
        font: Font name or path
        font_height: Font size in pixels
        address: Device MAC address (auto-discover if None)
        device_name: Device name to search for (default: "CoolLEDX")
        connection_timeout: Timeout for Bluetooth operations
        connection_retries: Number of connection retry attempts
    """
    # Validate pattern
    pattern_lower = pattern.lower()
    if pattern_lower not in PATTERN_MAP:
        raise ValueError(
            f"Invalid pattern '{pattern}'. Must be one of: {', '.join(PATTERN_MAP.keys())}"
        )

    try:
        # Create and connect client
        logger.info("Connecting to CoolLEDX device...")
        client = Client(
            address=address,
            device_name=device_name,
            connection_timeout=connection_timeout,
            connection_retries=connection_retries,
        )

        await client.connect()
        logger.info(
            f"✓ Connected to {client.ble_device.name} at {client.ble_device.address}"
        )
        logger.info(f"  Display size: {client.width}x{client.height}px")

        # Initialize the device
        logger.info("Initializing device...")
        await client.send_command(Initialize())

        # Set brightness if specified
        if brightness >= 0 and brightness <= 255:
            logger.info(f"Setting brightness to {brightness}")
            await client.send_command(SetBrightness(brightness))

        # Set the display mode/pattern
        mode = PATTERN_MAP[pattern_lower]
        if mode != Mode.STATIC:
            logger.info(f"Setting pattern to '{pattern}'")
            await client.send_command(SetMode(mode))

            # For scrolling modes, adjust speed if provided
            if speed != 512:
                logger.info(f"Setting speed to {speed}")
                await client.send_command(SetSpeed(speed))

        # Display the text
        logger.info(f'Displaying text: "{text}"')
        logger.info(f'  Color: {color}')
        logger.info(f'  Background: {background_color}')
        logger.info(f'  Pattern: {pattern}')

        text_command = SetText(
            text,
            default_color=color,
            background_color=background_color,
            font=font,
            font_height=font_height,
        )
        await client.send_command(text_command)

        logger.info("✓ Text displayed successfully!")

        # Keep connection alive for a moment to see the result
        await asyncio.sleep(1)

    except ValueError as e:
        logger.error(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Failed to display text: {e}")
        sys.exit(1)
    finally:
        try:
            await client.disconnect()
            logger.info("Disconnected from device")
        except Exception:
            pass


def main() -> None:
    """Parse command line arguments and display text."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Display text on a CoolLEDX LED sign",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Simple text
  python display_text.py "Hello World"

  # With custom color
  python display_text.py "Hello" --color red

  # With hex color
  python display_text.py "Hello" --color "#FF0000"

  # With scrolling pattern
  python display_text.py "Scroll Me" --pattern left --speed 128

  # Specific device by MAC address
  python display_text.py "Hello" --address "AA:BB:CC:DD:EE:FF"

  # Custom font
  python display_text.py "Hello" --font courier --font-height 16
        """,
    )

    parser.add_argument(
        "text",
        help="Text to display",
    )
    parser.add_argument(
        "--color",
        default="white",
        help='Text color as CSS name (red, blue, etc.) or #RRGGBB hex (default: white)',
    )
    parser.add_argument(
        "--background-color",
        default="black",
        help='Background color as CSS name or #RRGGBB hex (default: black)',
    )
    parser.add_argument(
        "--pattern",
        default="static",
        help=get_pattern_help(),
    )
    parser.add_argument(
        "--speed",
        type=int,
        default=128,
        help="Scroll speed for animations (0-255, default: 128)",
    )
    parser.add_argument(
        "--brightness",
        type=int,
        default=-1,
        help="LED brightness (0-255, or -1 to not set, default: -1)",
    )
    parser.add_argument(
        "--font",
        default="arial",
        help="Font name or path (default: arial)",
    )
    parser.add_argument(
        "--font-height",
        type=int,
        default=13,
        help="Font size in pixels (default: 13)",
    )
    parser.add_argument(
        "--address",
        default=None,
        help="Device MAC address (auto-discover if not specified)",
    )
    parser.add_argument(
        "--device-name",
        default="CoolLEDX",
        help="Device name to search for (default: CoolLEDX)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="Bluetooth connection timeout in seconds (default: 10.0)",
    )
    parser.add_argument(
        "--retries",
        type=int,
        default=5,
        help="Number of connection retry attempts (default: 5)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )

    args = parser.parse_args()

    # Configure logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    # Run the async function
    asyncio.run(
        display_text(
            args.text,
            color=args.color,
            background_color=args.background_color,
            pattern=args.pattern,
            speed=args.speed,
            brightness=args.brightness,
            font=args.font,
            font_height=args.font_height,
            address=args.address,
            device_name=args.device_name,
            connection_timeout=args.timeout,
            connection_retries=args.retries,
        )
    )


if __name__ == "__main__":
    main()
