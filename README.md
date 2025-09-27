# Sonos Controller

A Python-based controller for older Sonos systems that may not be compatible with the latest Sonos app.

## Features

- Web-based interface for easy control
- Command-line interface for automation
- Works with older Sonos hardware
- Local network communication (no cloud dependency)
- Volume control, play/pause, mute functionality
- Real-time status updates

## Installation

1. Clone this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Web Interface
```bash
python app.py
```
Then open http://localhost:5000 in your browser

### Command Line
```bash
# List all speakers
python cli.py list

# Play on a speaker
python cli.py play "Living Room"

# Set volume
python cli.py volume "Living Room" --volume 50

# Check status
python cli.py status "Living Room"
```

## Requirements

- Python 3.7+
- Sonos speakers on the same network
- Network discovery enabled on speakers

## Troubleshooting

If no speakers are found:
- Ensure speakers are powered on
- Check network connectivity
- Verify speakers are on the same subnet
- Try the discover button in the web interface