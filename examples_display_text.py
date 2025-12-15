#!/usr/bin/env python3
"""
Examples showing how to use the display_text script and CoolLEDX driver.

Run individual examples by calling the functions from Python:
    python -c "from examples_display_text import *; import asyncio; asyncio.run(simple_hello())"
"""

import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from coolledx.client import Client
from coolledx.commands import Initialize, SetMode, SetText, SetSpeed, SetBrightness
from coolledx import Mode


async def simple_hello() -> None:
    """Display a simple 'Hello' message."""
    async with Client() as client:
        await client.send_command(Initialize())
        await client.send_command(SetText("Hello"))
        print("✓ Displayed 'Hello'")


async def colored_text() -> None:
    """Display text with custom colors."""
    async with Client() as client:
        await client.send_command(Initialize())

        # Red text
        await client.send_command(SetText("RED", default_color="red"))
        await asyncio.sleep(2)

        # Blue text
        await client.send_command(SetText("BLUE", default_color="blue"))
        await asyncio.sleep(2)

        # Green text with black background
        await client.send_command(
            SetText("GREEN", default_color="green", background_color="black")
        )
        print("✓ Displayed colored text")


async def scrolling_text() -> None:
    """Display scrolling text."""
    async with Client() as client:
        await client.send_command(Initialize())

        # Scrolling left
        await client.send_command(SetMode(Mode.LEFT))
        await client.send_command(SetSpeed(128))
        await client.send_command(SetText("Scrolling Left"))
        await asyncio.sleep(3)

        # Scrolling right
        await client.send_command(SetMode(Mode.RIGHT))
        await client.send_command(SetSpeed(100))
        await client.send_command(SetText("Scrolling Right"))
        await asyncio.sleep(3)

        # Scrolling up
        await client.send_command(SetMode(Mode.UP))
        await client.send_command(SetSpeed(80))
        await client.send_command(SetText("Scrolling Up"))
        print("✓ Displayed scrolling text")


async def different_modes() -> None:
    """Display text in different animation modes."""
    modes = [
        (Mode.STATIC, "Static"),
        (Mode.LEFT, "Scrolling Left"),
        (Mode.RIGHT, "Scrolling Right"),
        (Mode.UP, "Scrolling Up"),
        (Mode.DOWN, "Scrolling Down"),
        (Mode.SNOWFLAKE, "Snowflake"),
    ]

    async with Client() as client:
        await client.send_command(Initialize())

        for mode, description in modes:
            print(f"  Displaying: {description}")
            await client.send_command(SetMode(mode))
            await client.send_command(SetText(description))
            await asyncio.sleep(2)

        print("✓ Displayed all modes")


async def brightness_control() -> None:
    """Demonstrate brightness control."""
    async with Client() as client:
        await client.send_command(Initialize())

        # Very bright
        await client.send_command(SetBrightness(255))
        await client.send_command(SetText("MAX BRIGHT"))
        await asyncio.sleep(2)

        # Medium brightness
        await client.send_command(SetBrightness(128))
        await client.send_command(SetText("MEDIUM"))
        await asyncio.sleep(2)

        # Very dim
        await client.send_command(SetBrightness(32))
        await client.send_command(SetText("DIM"))
        await asyncio.sleep(2)

        # Reset to normal
        await client.send_command(SetBrightness(200))
        print("✓ Demonstrated brightness control")


async def speed_variations() -> None:
    """Show text at different scroll speeds."""
    async with Client() as client:
        await client.send_command(Initialize())
        await client.send_command(SetMode(Mode.LEFT))

        speeds = [
            (50, "VERY SLOW"),
            (100, "SLOW"),
            (150, "MEDIUM"),
            (200, "FAST"),
            (250, "VERY FAST"),
        ]

        for speed, text in speeds:
            print(f"  Speed {speed}: {text}")
            await client.send_command(SetSpeed(speed))
            await client.send_command(SetText(text))
            await asyncio.sleep(2)

        print("✓ Demonstrated speed variations")


async def hex_colors() -> None:
    """Display text with hex colors."""
    async with Client() as client:
        await client.send_command(Initialize())

        colors = [
            ("#FF0000", "Red"),
            ("#00FF00", "Green"),
            ("#0000FF", "Blue"),
            ("#FFFF00", "Yellow"),
            ("#FF00FF", "Magenta"),
            ("#00FFFF", "Cyan"),
        ]

        for hex_color, name in colors:
            print(f"  Color {hex_color}: {name}")
            await client.send_command(
                SetText(name, default_color=hex_color, background_color="black")
            )
            await asyncio.sleep(1)

        print("✓ Displayed hex colors")


async def combined_effects() -> None:
    """Combine multiple effects for dramatic display."""
    async with Client() as client:
        await client.send_command(Initialize())

        # Bright red scrolling text
        await client.send_command(SetBrightness(255))
        await client.send_command(SetMode(Mode.LEFT))
        await client.send_command(SetSpeed(100))
        await client.send_command(SetText("ALERT!", default_color="red"))
        await asyncio.sleep(3)

        # Dim blue static text
        await client.send_command(SetBrightness(50))
        await client.send_command(SetMode(Mode.STATIC))
        await client.send_command(SetText("QUIET", default_color="blue"))
        await asyncio.sleep(2)

        # Reset
        await client.send_command(SetBrightness(200))
        print("✓ Displayed combined effects")


async def message_queue() -> None:
    """Display a sequence of messages."""
    messages = [
        ("Hello", "white"),
        ("World", "yellow"),
        ("Welcome", "green"),
        ("To LED", "blue"),
        ("Display", "magenta"),
    ]

    async with Client() as client:
        await client.send_command(Initialize())
        await client.send_command(SetMode(Mode.LEFT))
        await client.send_command(SetSpeed(120))

        for text, color in messages:
            print(f"  Displaying: {text} ({color})")
            await client.send_command(SetText(text, default_color=color))
            await asyncio.sleep(2)

        print("✓ Displayed message sequence")


def main() -> None:
    """Run available examples."""
    examples = {
        "1": ("Simple Hello", simple_hello),
        "2": ("Colored Text", colored_text),
        "3": ("Scrolling Text", scrolling_text),
        "4": ("Different Modes", different_modes),
        "5": ("Brightness Control", brightness_control),
        "6": ("Speed Variations", speed_variations),
        "7": ("Hex Colors", hex_colors),
        "8": ("Combined Effects", combined_effects),
        "9": ("Message Queue", message_queue),
    }

    print("CoolLEDX Display Text Examples")
    print("=" * 40)
    print("\nAvailable examples:")
    for key, (name, _) in examples.items():
        print(f"  {key}: {name}")

    print("\nUsage: python examples_display_text.py [number]")
    print("Example: python examples_display_text.py 1")

    if len(sys.argv) > 1:
        choice = sys.argv[1]
        if choice in examples:
            name, func = examples[choice]
            print(f"\nRunning: {name}")
            print("-" * 40)
            try:
                asyncio.run(func())
                print("-" * 40)
                print("✓ Example completed successfully")
            except KeyboardInterrupt:
                print("\n⚠ Interrupted by user")
            except Exception as e:
                print(f"✗ Error: {e}")
                sys.exit(1)
        else:
            print(f"Invalid choice: {choice}")
            sys.exit(1)
    else:
        print("\nTo run an example: python examples_display_text.py <number>")


if __name__ == "__main__":
    main()
