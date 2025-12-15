# CoolLEDX Display Text - Summary

I've created a complete command-line script and examples for displaying text on CoolLEDX LED signs.

## Files Created

### 1. **display_text.py** (Main Script)
A fully-featured command-line tool for displaying text on LED signs.

**Usage:**
```bash
python display_text.py "Your Text" [options]
```

**Key Features:**
- ✓ Auto-discover device or specify MAC address
- ✓ Support for all 8 display modes (static, left, right, up, down, snowflake, picture, laser)
- ✓ Full color control (CSS names or hex colors)
- ✓ Speed and brightness adjustment
- ✓ Custom fonts and sizes
- ✓ Background color support
- ✓ Connection retry logic
- ✓ Comprehensive error handling
- ✓ Verbose logging for troubleshooting

**Quick Examples:**
```bash
python display_text.py "Hello"                              # Simple text
python display_text.py "Hello" --color red                 # Red text
python display_text.py "Scroll" --pattern left --speed 100 # Scrolling
python display_text.py "Bright" --brightness 255           # Max brightness
python display_text.py "Alert!" --color "#FF0000" --pattern snowflake  # Alert
```

### 2. **QUICK_START.md**
One-page reference with the most common commands and examples.

Includes:
- Basic command syntax
- Common color names and hex values
- Pattern descriptions and speed values
- Real-world usage examples
- Device discovery options

### 3. **DISPLAY_GUIDE.md**
Comprehensive guide with detailed documentation.

Includes:
- Installation instructions
- All command-line options
- Supported colors reference
- Extensive examples
- Troubleshooting section
- Python API usage

### 4. **examples_display_text.py**
Interactive example script showing 9 different use cases.

Examples:
1. Simple "Hello" message
2. Colored text displays
3. Scrolling text
4. Different animation modes
5. Brightness control
6. Speed variations
7. Hex color examples
8. Combined effects (brightness + speed + color)
9. Message queue/sequence

**Run examples:**
```bash
python examples_display_text.py 1    # Run example 1
python examples_display_text.py 5    # Run example 5
```

## Installation

```bash
# Install dependencies
pip install Pillow bleak

# Make script executable (optional)
chmod +x display_text.py
```

## Usage Patterns

### Pattern (Display Modes)
- **static** - No movement (default)
- **left** - Scroll from right to left
- **right** - Scroll from left to right
- **up** - Scroll from bottom to top
- **down** - Scroll from top to bottom
- **snowflake** - Snowflake effect
- **picture** - Picture mode
- **laser** - Laser animation

### Speed Values (0-255)
- 0-50: Very slow scrolling
- 51-150: Normal scrolling
- 151-255: Fast scrolling
- (Note: Speed only affects scrolling modes)

### Color Support
- **CSS Names:** red, blue, green, yellow, white, black, purple, orange, pink, cyan, magenta, etc.
- **Hex Values:** #RRGGBB format (e.g., #FF0000 for red)

## Common Commands

```bash
# Display static text
python display_text.py "Status: OK"

# Red scrolling text
python display_text.py "Warning!" --color red --pattern left

# Large bright blue text
python display_text.py "ALERT" --color blue --font-height 16 --brightness 255

# Slow scrolling yellow on black
python display_text.py "News Update" --color yellow --pattern left --speed 200 --background-color black

# Connect to specific device
python display_text.py "Hello" --address "AA:BB:CC:DD:EE:FF"

# Debug connection issues
python display_text.py "Test" --verbose --timeout 15 --retries 10
```

## Python API

You can also import and use the display_text function directly:

```python
import asyncio
from display_text import display_text

asyncio.run(
    display_text(
        "Hello World",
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

## Features

✓ **Simple CLI Interface** - Easy to use, intuitive command structure
✓ **Full Pattern Support** - All 8 display modes available
✓ **Color Flexibility** - CSS names and hex colors
✓ **Speed Control** - Adjust scrolling speed (0-255)
✓ **Brightness Control** - Control LED brightness
✓ **Font Customization** - Custom fonts and sizes
✓ **Device Discovery** - Auto-detect or specify device
✓ **Robust Connection** - Configurable retry logic and timeouts
✓ **Error Handling** - Comprehensive error messages
✓ **Logging** - Optional verbose output for debugging
✓ **Examples** - 9 interactive examples for learning
✓ **Documentation** - Complete guides and references

## Troubleshooting

### Device Not Found
```bash
# Try with longer timeout and more retries
python display_text.py "Hello" --timeout 15 --retries 10

# Specify device MAC address
python display_text.py "Hello" --address "AA:BB:CC:DD:EE:FF"

# Enable verbose logging
python display_text.py "Hello" --verbose
```

### Text Looks Wrong
```bash
# Adjust font size
python display_text.py "Hello" --font-height 11

# Try different font
python display_text.py "Hello" --font courier
```

### Colors Not Visible
```bash
# Increase brightness
python display_text.py "Hello" --brightness 255

# Use hex color instead of name
python display_text.py "Hello" --color "#FF0000"
```

## Next Steps

1. **Try the quick start:**
   ```bash
   python display_text.py "Hello World"
   ```

2. **Read the guides:**
   - Start with `QUICK_START.md` for fast reference
   - Check `DISPLAY_GUIDE.md` for detailed documentation

3. **Run the examples:**
   ```bash
   python examples_display_text.py 1  # Simple hello
   python examples_display_text.py 5  # Brightness control
   python examples_display_text.py 9  # Message sequence
   ```

4. **Get help:**
   ```bash
   python display_text.py --help
   ```

## Implementation Details

The script is built on top of the CoolLEDX driver and provides:

- **Async/await support** - Non-blocking Bluetooth operations
- **Automatic device discovery** - Scans for CoolLEDX devices
- **Command sequencing** - Initialize device before sending commands
- **Error handling** - Graceful handling of connection and command errors
- **Clean resource management** - Async context managers for safe cleanup

All display modes and settings are controlled through the CoolLEDX driver's command system, which handles:
- Protocol encoding/decoding
- Byte escaping and checksums
- Image rendering (text to bitmap conversion)
- Bluetooth communication with Bleak

## License

MIT License - Same as CoolLEDX Driver
