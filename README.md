# 📺 SmartTV-StreamController

An open-source, modular Python library and CLI utility designed to control Smart TVs, Google TV devices, and Android TV Boxes over local Wi-Fi networks using Chromecast and local HTTP streaming protocols.

## 🚀 Features

* **Remote Media Casting:** Play direct public stream URLs (MP4/MP3) on target TV screens.
* **Local File Streaming:** Dynamically hosts a background HTTP server on local PC to stream video and audio files from disk to TV.
* **Volume Control:** Adjust TV hardware volume programmatically.
* **Graceful Disconnection:** Stops playback sessions, quits receiver apps, and safely releases local network sockets.
* **Flexible Architecture:** Import as a reusable Python module or interact directly via the built-in CLI.

---

## 📦 Requirements & Installation

### Prerequisites
* Python 3.8+
* Target TV and Host PC connected to the same local subnet.

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/SmartTV-StreamController.git](https://github.com/YOUR_USERNAME/SmartTV-StreamController.git)
   cd SmartTV-StreamController
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 Quick Start

### 1. Interactive CLI Mode

Run the controller script directly to open the interactive terminal manager:

```bash
python smart_tv_controller.py
```

### 2. Python Import Usage

Integrate `SmartTVController` into your existing automation scripts or projects:

```python
from smart_tv_controller import SmartTVController

# Initialize controller with target device IP
tv = SmartTVController(chromecast_ip="192.168.0.23")

if tv.connect():
    # Adjust volume level to 30%
    tv.set_volume(0.3)

    # Stream a local video file from local disk
    tv.stream_local_file(r"C:\Media\sample_video.mp4")

    # Stop playback and release session
    tv.stop_and_disconnect()
```

---

## 🛠️ How It Works

* **Control Pipeline:** Uses `pychromecast` to handle network discovery, session initiation, receiver app lifecycle, and volume commands.
* **Media Delivery Pipeline:** Spawns a multi-threaded Python `http.server` bound to the local IP interface, converting local disk files into accessible media streams over local LAN.

---

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for more information.