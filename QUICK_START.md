# Quick Start - CoolLEDX Display Text

## Installation
```bash
pip install Pillow bleak
```

## Basic Commands

### Hello World
```bash
python display_text.py "Hello World"
```

### Colors
```bash
# CSS color names
python display_text.py "Red" --color red
python display_text.py "Blue" --color blue

# Hex colors
python display_text.py "Purple" --color "#AA00FF"
```

### Scrolling & Animations
```bash
python display_text.py "Scroll Left" --pattern left
python display_text.py "Scroll Right" --pattern right
python display_text.py "Scroll Up" --pattern up
python display_text.py "Scroll Down" --pattern down
```

### Speed Control
```bash
python display_text.py "Fast!" --pattern left --speed 50
python display_text.py "Slow..." --pattern left --speed 200
```

### Brightness
```bash
python display_text.py "Bright" --brightness 255
python display_text.py "Dim" --brightness 100
```

### Font Size
```bash
python display_text.py "Big Text" --font-height 16
python display_text.py "Small Text" --font-height 10
```

### Background Color
```bash
python display_text.py "Hello" --color white --background-color blue
python display_text.py "Alert" --color yellow --background-color red
```

## Patterns (Display Modes)
- `static` - Still (default)
- `left` - Scroll left
- `right` - Scroll right
- `up` - Scroll up
- `down` - Scroll down
- `snowflake` - Snowflake effect
- `picture` - Picture mode
- `laser` - Laser animation

## Speed Values
- 0-50: Very slow
- 51-150: Normal
- 151-255: Fast

## Common Color Names
**Reds**: red, crimson, darkred, lightcoral, salmon
**Greens**: green, darkgreen, limegreen, lime, seagreen
**Blues**: blue, darkblue, royalblue, lightblue, skyblue
**Yellows**: yellow, gold, khaki, lemonchiffon
**Purples**: purple, magenta, indigo, violet
**Others**: white, black, gray, orange, pink, brown

## Device Discovery
```bash
# Auto-discover (if only one device nearby)
python display_text.py "Hello"

# By MAC address
python display_text.py "Hello" --address "AA:BB:CC:DD:EE:FF"

# By device name
python display_text.py "Hello" --device-name "CoolLEDX"
```

## Combined Examples
```bash
# Alert in red, scrolling slowly
python display_text.py "ALERT!" --color red --pattern left --speed 100

# Welcome message in green
python display_text.py "Welcome!" --color green --font-height 14

# Blue on yellow, centered
python display_text.py "STATUS" --color blue --background-color yellow

# Large, bright blue text scrolling right
python display_text.py "NEWS" --color blue --font-height 16 --pattern right --brightness 255

# Dim yellow text scrolling left slowly
python display_text.py "Low Power" --color yellow --pattern left --speed 200 --brightness 50
```

## Help
```bash
python display_text.py --help
```

## Verbose Debug
```bash
python display_text.py "Test" --verbose
```
