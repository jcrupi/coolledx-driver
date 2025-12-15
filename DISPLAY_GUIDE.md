# CoolLEDX Display Text Guide

Quick and easy script to display text on CoolLEDX Bluetooth LED signs.

## Installation

First, install dependencies:

```bash
pip install Pillow bleak
```

## Basic Usage

### Simple "Hello" text:
```bash
python display_text.py "Hello"
```

### With color:
```bash
python display_text.py "Hello" --color red
python display_text.py "Hello" --color blue
python display_text.py "Hello" --color green
```

### With hex color:
```bash
python display_text.py "Hello" --color "#FF0000"  # Red
python display_text.py "Hello" --color "#00FF00"  # Green
python display_text.py "Hello" --color "#0000FF"  # Blue
```

### With scrolling pattern:
```bash
python display_text.py "Scroll Me" --pattern left
python display_text.py "Scroll Me" --pattern right
python display_text.py "Scroll Me" --pattern up
python display_text.py "Scroll Me" --pattern down
```

### With animation speed:
```bash
python display_text.py "Fast" --pattern left --speed 50
python display_text.py "Slow" --pattern left --speed 200
```

### With custom background:
```bash
python display_text.py "Hello" --color white --background-color blue
python display_text.py "Hello" --color "#FFFF00" --background-color "#000000"
```

## Display Patterns

Available patterns:
- **static** - No movement (default)
- **left** - Scroll left
- **right** - Scroll right
- **up** - Scroll up
- **down** - Scroll down
- **snowflake** - Snowflake animation
- **picture** - Picture mode
- **laser** - Laser animation

## All Options

```bash
python display_text.py TEXT [OPTIONS]
```

### Positional Arguments
- `TEXT` - Text to display (required)

### Color Options
- `--color COLOR` - Text color (CSS name or #RRGGBB hex, default: white)
- `--background-color COLOR` - Background color (default: black)

### Display Options
- `--pattern PATTERN` - Display pattern: static, left, right, up, down, snowflake, picture, laser (default: static)
- `--speed SPEED` - Scroll speed 0-255 (default: 128)
- `--brightness BRIGHTNESS` - LED brightness 0-255 (default: -1 = don't set)

### Font Options
- `--font FONT` - Font name or path (default: arial)
- `--font-height FONT_HEIGHT` - Font size in pixels (default: 13)

### Device Options
- `--address ADDRESS` - Device MAC address (auto-discover if not specified)
- `--device-name DEVICE_NAME` - Device name to search for (default: CoolLEDX)
- `--timeout TIMEOUT` - Connection timeout in seconds (default: 10.0)
- `--retries RETRIES` - Number of retry attempts (default: 5)

### Other Options
- `--verbose` - Enable detailed logging
- `--help` - Show help message

## Supported Colors

CSS color names:
- Red: `red`, `darkred`, `crimson`, `lightcoral`
- Green: `green`, `darkgreen`, `limegreen`, `lightgreen`
- Blue: `blue`, `darkblue`, `royalblue`, `lightblue`
- Yellow: `yellow`, `gold`, `khaki`
- Purple: `purple`, `magenta`, `indigo`
- White: `white`, `whitesmoke`
- Black: `black`
- And many more CSS color names...

Hex colors:
- `#FF0000` - Red
- `#00FF00` - Green
- `#0000FF` - Blue
- `#FFFFFF` - White
- `#000000` - Black
- `#FFFF00` - Yellow
- `#FF00FF` - Magenta
- `#00FFFF` - Cyan

## Examples

### Scrolling announcement
```bash
python display_text.py "IMPORTANT NOTICE" --color red --pattern left --speed 100
```

### Status display
```bash
python display_text.py "ONLINE" --color green --pattern static --brightness 255
```

### Emergency alert
```bash
python display_text.py "ALERT!" --color "#FF0000" --background-color black --pattern snowflake
```

### Scrolling welcome
```bash
python display_text.py "Welcome to the Show!" --color "#00FF00" --pattern right --speed 150 --font-height 14
```

### Custom brightness
```bash
python display_text.py "Night Mode" --color blue --brightness 50
```

### Multiple devices
```bash
# Connect to specific device by MAC address
python display_text.py "Hello" --address "AA:BB:CC:DD:EE:FF"

# Connect to device with custom name
python display_text.py "Hello" --device-name "CoolLEDM"
```

## Troubleshooting

### Device not found
- Make sure the device is powered on and within Bluetooth range
- Check device name with `--device-name` if not using default "CoolLEDX"
- Increase timeout: `--timeout 15.0`
- Increase retries: `--retries 10`

### Text appears garbled
- Adjust font size: `--font-height 11` or `--font-height 14`
- Try a different font: `--font courier` or `--font monospace`
- Simplify the text (avoid special characters)

### Colors don't look right
- Try using hex colors instead of names
- Check if the device supports the chosen color
- Increase brightness: `--brightness 200`

### Connection issues
- Increase timeout: `--timeout 15.0`
- Increase retries: `--retries 10`
- Try specifying the exact device address: `--address "AA:BB:CC:DD:EE:FF"`
- Enable verbose logging: `--verbose`

## Python API

You can also use the script as a Python module:

```python
import asyncio
from display_text import display_text

asyncio.run(
    display_text(
        "Hello World",
        color="red",
        pattern="left",
        speed=128,
    )
)
```

## License

MIT License - Same as CoolLEDX Driver
