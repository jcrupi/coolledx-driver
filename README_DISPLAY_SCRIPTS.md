# CoolLEDX Display Scripts

Complete command-line solution for controlling CoolLEDX Bluetooth LED signs with text, colors, and animation patterns.

## Quick Start (30 seconds)

```bash
# Install dependencies
pip install Pillow bleak

# Display "Hello" on the LED sign
python display_text.py "Hello"

# With color and animation
python display_text.py "Scroll Me" --color red --pattern left --speed 100
```

That's it! The script auto-discovers your device and displays the text.

## Files in This Package

| File | Purpose |
|------|---------|
| `display_text.py` | Main CLI script for displaying text |
| `examples_display_text.py` | 9 interactive examples |
| `QUICK_START.md` | One-page reference guide |
| `DISPLAY_GUIDE.md` | Comprehensive documentation |
| `DISPLAY_TEXT_SUMMARY.md` | Feature overview and API guide |
| `display_config_examples.json` | Configuration examples and presets |
| `README_DISPLAY_SCRIPTS.md` | This file |

## Installation

### Prerequisites
- Python 3.7+
- Bluetooth device on your computer
- CoolLEDX LED sign (powered on and in range)

### Install Dependencies
```bash
pip install Pillow bleak
```

That's all you need!

## Basic Usage

### Simplest Example
```bash
python display_text.py "Hello World"
```

### With Color
```bash
# CSS color names
python display_text.py "Hello" --color red
python display_text.py "Alert" --color blue

# Hex colors
python display_text.py "Text" --color "#FF0000"
```

### With Animation
```bash
python display_text.py "Scroll" --pattern left --speed 100
```

### Brightness
```bash
python display_text.py "Bright" --brightness 255
python display_text.py "Dim" --brightness 50
```

### Combine Everything
```bash
python display_text.py "ALERT!" \
  --color red \
  --pattern left \
  --speed 100 \
  --brightness 255 \
  --font-height 16
```

## Available Patterns

```
static    → No movement (default)
left      → Scroll from right to left
right     → Scroll from left to right
up        → Scroll from bottom to top
down      → Scroll from top to bottom
snowflake → Snowflake animation
picture   → Picture mode
laser     → Laser animation
```

## All Command-Line Options

```
usage: display_text.py [-h] [--color COLOR] [--background-color COLOR]
                       [--pattern PATTERN] [--speed SPEED]
                       [--brightness BRIGHTNESS] [--font FONT]
                       [--font-height FONT_HEIGHT] [--address ADDRESS]
                       [--device-name DEVICE_NAME] [--timeout TIMEOUT]
                       [--retries RETRIES] [--verbose]
                       text

Positional Arguments:
  text                    Text to display (required)

Color Options:
  --color COLOR           Text color (CSS name or #RRGGBB hex)
  --background-color      Background color (default: black)

Display Options:
  --pattern PATTERN       Display mode (default: static)
  --speed SPEED           Scroll speed 0-255 (default: 128)
  --brightness BRIGHTNESS LED brightness 0-255 (default: -1, don't set)

Font Options:
  --font FONT            Font name or path (default: arial)
  --font-height HEIGHT   Font size in pixels (default: 13)

Device Options:
  --address ADDRESS       Device MAC address (auto-discover if not set)
  --device-name NAME      Device name to search for (default: CoolLEDX)
  --timeout SECONDS       Connection timeout (default: 10.0)
  --retries COUNT         Retry attempts (default: 5)

Other:
  --verbose               Enable debug logging
  --help                  Show help message
```

## Common Examples

### Status Messages
```bash
# Server is online
python display_text.py "ONLINE" --color green --brightness 255

# Server is offline
python display_text.py "OFFLINE" --color red --brightness 200

# In maintenance
python display_text.py "MAINTENANCE" --color yellow --pattern snowflake
```

### Alerts
```bash
# Warning - scrolling red text
python display_text.py "WARNING!" --color red --pattern left --speed 100

# Critical alert
python display_text.py "CRITICAL!" \
  --color "#FF0000" \
  --brightness 255 \
  --pattern snowflake \
  --font-height 16

# Gentle reminder
python display_text.py "Reminder..." --color blue --brightness 100 --speed 200
```

### Information Displays
```bash
# News ticker scrolling slowly
python display_text.py "Breaking News" --color yellow --pattern left --speed 200

# Event announcement
python display_text.py "Event Starts Soon" --color "#00FF00" --font-height 14

# Temperature display
python display_text.py "22°C" --color blue --pattern static
```

### Night Mode
```bash
python display_text.py "Night" --color blue --brightness 30
```

## Device Discovery

### Auto-Discovery (Default)
If you only have one CoolLEDX device nearby:
```bash
python display_text.py "Hello"
```

### By MAC Address
```bash
python display_text.py "Hello" --address "AA:BB:CC:DD:EE:FF"
```

### By Device Name
```bash
python display_text.py "Hello" --device-name "CoolLEDM"
```

### Connection Troubleshooting
```bash
# More time to find device
python display_text.py "Hello" --timeout 15.0

# More retries
python display_text.py "Hello" --retries 10

# Debug output
python display_text.py "Hello" --verbose
```

## Running Examples

The `examples_display_text.py` script contains 9 interactive examples:

```bash
# List available examples
python examples_display_text.py

# Run example 1 (Simple Hello)
python examples_display_text.py 1

# Run example 5 (Brightness Control)
python examples_display_text.py 5

# Run example 9 (Message Queue)
python examples_display_text.py 9
```

### Available Examples
1. Simple "Hello" message
2. Colored text displays
3. Scrolling text
4. Different animation modes
5. Brightness control
6. Speed variations
7. Hex color examples
8. Combined effects
9. Message sequence

## Python API

You can also use the script as a Python module:

```python
import asyncio
from display_text import display_text

# Simple usage
asyncio.run(display_text("Hello World"))

# With options
asyncio.run(
    display_text(
        "Custom Text",
        color="red",
        pattern="left",
        speed=128,
        brightness=200,
    )
)
```

Or use the CoolLEDX driver directly:

```python
import asyncio
from src.coolledx.client import Client
from src.coolledx.commands import Initialize, SetText, SetMode
from src.coolledx import Mode

async def main():
    async with Client() as client:
        await client.send_command(Initialize())
        await client.send_command(SetMode(Mode.LEFT))
        await client.send_command(SetText("Hello", default_color="red"))

asyncio.run(main())
```

## Color Reference

### CSS Color Names
Common colors you can use by name:
- Reds: `red`, `darkred`, `crimson`, `salmon`
- Greens: `green`, `lime`, `seagreen`, `darkgreen`
- Blues: `blue`, `darkblue`, `royalblue`, `skyblue`
- Yellows: `yellow`, `gold`, `khaki`
- Purples: `purple`, `magenta`, `indigo`
- Other: `white`, `black`, `gray`, `orange`, `pink`, `brown`

### Hex Colors
RGB hex format: `#RRGGBB`
- Red: `#FF0000`
- Green: `#00FF00`
- Blue: `#0000FF`
- Cyan: `#00FFFF`
- Magenta: `#FF00FF`
- Yellow: `#FFFF00`
- White: `#FFFFFF`
- Black: `#000000`

## Speed Reference

- **0-50**: Very slow scrolling
- **51-150**: Normal scrolling (default: 128)
- **151-255**: Fast scrolling

Speed only affects scrolling modes (left, right, up, down).

## Brightness Reference

- **0**: Off
- **1-100**: Very dim
- **101-150**: Dim
- **151-200**: Normal
- **201-255**: Bright to maximum

## Troubleshooting

### Device Not Found
```bash
# Enable verbose to see what's happening
python display_text.py "Test" --verbose

# Use longer timeout
python display_text.py "Test" --timeout 15.0

# Try more retries
python display_text.py "Test" --retries 10

# Specify device directly
python display_text.py "Test" --address "AA:BB:CC:DD:EE:FF"
```

### Text Looks Wrong
```bash
# Try different font size
python display_text.py "Test" --font-height 11

# Use monospace font
python display_text.py "Test" --font monospace
```

### Colors Not Showing
```bash
# Increase brightness
python display_text.py "Test" --brightness 255

# Use hex colors instead of names
python display_text.py "Test" --color "#FF0000"

# Check background isn't same color as text
python display_text.py "Test" --color white --background-color black
```

### Slow Connection
```bash
# Check if device is nearby and powered on
# Try reducing timeout doesn't help:
python display_text.py "Test" --timeout 10.0

# If still slow, check Bluetooth interference
```

## Configuration Examples

See `display_config_examples.json` for pre-configured examples including:
- Simple messages
- Status displays
- Alert configurations
- Animation presets
- Color palettes

## Getting Help

```bash
# Show help
python display_text.py --help

# Show examples
python examples_display_text.py

# Read quick start
cat QUICK_START.md

# Read full documentation
cat DISPLAY_GUIDE.md
```

## Features

✓ Full pattern support (8 display modes)
✓ Color flexibility (CSS names & hex colors)
✓ Speed control (0-255)
✓ Brightness control (0-255)
✓ Custom fonts and sizes
✓ Auto device discovery
✓ Configurable timeouts and retries
✓ Comprehensive error handling
✓ Verbose logging for debugging
✓ Command-line and Python API
✓ Interactive examples
✓ Complete documentation

## Requirements

- Python 3.7+
- Pillow (for image rendering)
- Bleak (for Bluetooth)
- CoolLEDX LED sign

## License

MIT License - Same as CoolLEDX Driver

## Support

For issues with:
- **CoolLEDX Driver**: See main README.md
- **Display Script**: Check DISPLAY_GUIDE.md
- **Examples**: Run `python examples_display_text.py`
- **API Usage**: See DISPLAY_TEXT_SUMMARY.md

## Next Steps

1. **Try it now:** `python display_text.py "Hello"`
2. **Read quick start:** `cat QUICK_START.md`
3. **Run examples:** `python examples_display_text.py 1`
4. **Read full docs:** `cat DISPLAY_GUIDE.md`
5. **Use in your code:** See Python API section above

Enjoy! 🎉
