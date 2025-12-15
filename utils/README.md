# CoolLEDX Utility Scripts

Handy scripts for connecting to and inspecting CoolLEDX devices.

## Scripts

### `connect.py` - Simple Connection Test

Connects to a CoolLEDX device and verifies the connection.

**Usage:**

```bash
# Connect to first device found
python utils/connect.py

# Connect to specific device by MAC address
python utils/connect.py -a "XX:XX:XX:XX:XX:XX"

# With custom timeout (seconds)
python utils/connect.py --timeout 15.0

# With verbose logging
python utils/connect.py -v
```

**Output:**
```
INFO:__main__:Connecting to CoolLEDX device...
INFO:__main__:✓ Successfully connected!
INFO:__main__:  Device: CoolLEDX
INFO:__main__:  Address: XX:XX:XX:XX:XX:XX
INFO:__main__:  Dimensions: 48x12 pixels
INFO:__main__:Connection test successful!
```

### `device_info.py` - Detailed Device Information

Scans for CoolLEDX devices and retrieves detailed information.

**Usage:**

```bash
# Scan for all nearby devices
python utils/device_info.py --scan-only

# Get detailed info about first device found
python utils/device_info.py

# Get detailed info about specific device
python utils/device_info.py -a "XX:XX:XX:XX:XX:XX"

# With custom timeout
python utils/device_info.py --timeout 15.0

# With verbose logging
python utils/device_info.py -v
```

**Output - Scan Only:**
```
======================================================================
Found 1 device(s):

Device 1:
  Name:    CoolLEDX
  Address: XX:XX:XX:XX:XX:XX
  RSSI:    -45 dBm
  Display: 48x12 pixels (576 total)
  Raw Mfg Data: xx...xx
======================================================================
```

**Output - Detailed Info:**
```
======================================================================
DEVICE INFORMATION
======================================================================
{
  "device": {
    "name": "CoolLEDX",
    "address": "XX:XX:XX:XX:XX:XX",
    "rssi": -45
  },
  "display": {
    "width": 48,
    "height": 12,
    "pixels": 576,
    "aspect_ratio": "48:12"
  },
  "communication": {
    "characteristic_uuid": "0000fff1-0000-1000-8000-00805f9b34fb",
    "connection_timeout": 10.0,
    "command_timeout": 1.0
  },
  "hardware": {
    "type": "CoolLED"
  }
}
======================================================================
```

## Common Use Cases

### Discover all devices
```bash
python utils/device_info.py --scan-only
```

### Verify specific device is reachable
```bash
python utils/connect.py -a "AA:BB:CC:DD:EE:FF"
```

### Get complete device information for integration
```bash
python utils/device_info.py -a "AA:BB:CC:DD:EE:FF"
```

### Troubleshoot connection issues with verbose logging
```bash
python utils/device_info.py -v
python utils/connect.py -v
```

## Requirements

- Python 3.11+
- coolledx package (installed in same environment)
- bleak (BLE library)

## Notes

- These scripts use the same underlying client library as the main CLI
- They automatically add the `src` directory to Python path, so they can be run from anywhere
- Connection timeouts default to 10 seconds, adjustable with `--timeout`
- Verbose logging (`-v`) shows all BLE and coolledx debug messages
