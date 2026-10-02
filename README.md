# SmartTV-StreamController

A Python library and CLI utility for controlling compatible Smart TV, Google TV, and Android TV devices over a local network.

## Overview

SmartTV-StreamController provides a simple Python interface for casting media, streaming local files, controlling receiver volume, and managing playback sessions.

## Requirements

- Python 3.8 or newer
- A compatible Chromecast / Google TV / Android TV receiver
- Host and receiver on the same local network
- `pychromecast`

## Installation

```bash
git clone https://github.com/Hakitoxx/SmartTV-StreamController.git
cd SmartTV-StreamController
python -m pip install -r requirements.txt
```

## Usage

### CLI
```bash
python smart_tv_controller.py
```

### Python API
```python
from smart_tv_controller import SmartTVController

tv = SmartTVController(chromecast_ip="192.168.0.23")

if tv.connect():
    tv.set_volume(0.3)
    tv.stream_local_file(r"C:\Media\sample_video.mp4")
    tv.stop_and_disconnect()
```

Replace the example IP address and file path with values for your own network and media file.

## Architecture

```text
Python application
       |
       v
SmartTVController
       |
       +---- PyChromecast ----> Compatible receiver
       |
       +---- Local HTTP server -> Media file
```

`PyChromecast` handles receiver communication and playback control. Local files are served through a temporary HTTP server so the receiver can access selected media over the LAN.

## Security & Network Notes

When local-file streaming is enabled, the temporary HTTP server makes the selected media reachable by devices that can access the host on the local network. Use the application only on networks you trust and avoid sharing sensitive files.

## Compatibility

Receiver capabilities vary by device model, firmware, installed applications, and supported media formats. A successful connection does not guarantee that every media URL or file format will play correctly.

## License

MIT License. See [LICENSE](LICENSE) for the full license text.