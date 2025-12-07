# UUIDv1 Voucher Generator

A Python tool for generating UUIDv1-based vouchers with custom node IDs, clock sequences, and time ranges.

## Features

- 🔧 Custom Node ID configuration
- ⏰ Configurable clock sequence
- 📅 Flexible time range selection
- 📝 Batch voucher generation (one per minute)
- 💾 Formatted output with timestamps

## Requirements

- Python 3.6 or higher
- No external dependencies (uses standard library only)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/r007sec/uuidv1-generator.git
cd uuid-voucher-generator
```

2. No additional installation needed - uses Python standard library only!

## Usage

Run the script:
```bash
python uuidv1-generator.py
```

Follow the interactive prompts to:
1. Enter your Node ID (12 hex characters)
2. Enter your Clock Sequence (hex or decimal)
3. Set the date and time range
4. Confirm generation

### Example Input
```
Node ID: 026ccdf7d769
Clock Sequence: ac99
Date: 2025-11-20
Time Range: 10:00 - 11:30 UTC
```

### Example Output

The script generates a text file `vouchers_YYYYMMDD_HHMM-HHMM.txt` containing:
```
[2025-11-20 10:00] 6c8f9a1e-a6f0-11ef-ac99-026ccdf7d769
[2025-11-20 10:01] 6c8f9dc4-a6f0-11ef-ac99-026ccdf7d769
[2025-11-20 10:02] 6c8fa16a-a6f0-11ef-ac99-026ccdf7d769
...
```

## How It Works

UUIDv1 combines:
- **Timestamp**: 60-bit value representing time since UUID epoch
- **Clock Sequence**: 14-bit counter for uniqueness
- **Node ID**: 48-bit identifier (typically MAC address)

This tool allows you to control all three components for predictable UUID generation.

## Use Cases

- Testing systems that use UUIDv1
- Generating sequential vouchers
- Educational purposes (understanding UUID structure)
- Batch credential generation

## License

MIT License - see LICENSE file for details

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.
```

**Create a .gitignore:**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Generated voucher files
vouchers_*.txt

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
```
