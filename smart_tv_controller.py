import sys
import time
import os
import http.server
import socketserver
import threading
import pychromecast


class SmartTVController:
    def __init__(self, chromecast_ip: str, port: int = 8000):
        self.chromecast_ip = chromecast_ip
        self.port = port
        self.cast = None
        self.browser = None
        self.server = None
        self.server_thread = None

    def connect(self) -> bool:
        # Establish connection with the target Chromecast device using IP address
        print(f"[*] Connecting to Chromecast at {self.chromecast_ip}...")
        try:
            chromecasts, browser = pychromecast.get_chromecasts(known_hosts=[self.chromecast_ip])
            if not chromecasts:
                print(f"[!] Error: No Chromecast device found at {self.chromecast_ip}")
                return False
            
            self.browser = browser
            self.cast = chromecasts[0]
            self.cast.wait()
            
            # Fetch the device friendly name
            device_name = getattr(self.cast, 'name', None) or self.cast.cast_info.friendly_name
            print(f"[+] Successfully connected to: {device_name}")
            return True
        except Exception as e:
            print(f"[!] Connection failed: {e}")
            return False

    def set_volume(self, level: float):
        # Change device volume level between 0.0 and 1.0
        if not self.cast:
            print("[!] Not connected to TV.")
            return
        
        # Keep volume level inside 0.0 - 1.0 boundaries
        level = max(0.0, min(1.0, level))
        self.cast.set_volume(level)
        print(f"[+] Volume adjusted to {int(level * 100)}%")

    def play_remote_media(self, media_url: str, content_type: str = 'video/mp4'):
        # Play a direct public MP4/MP3 media link on TV
        if not self.cast:
            print("[!] Not connected to TV.")
            return

        print(f"[*] Streaming media from URL: {media_url}")
        mc = self.cast.media_controller
        mc.play_media(media_url, content_type)
        mc.block_until_active()
        print("[+] Playback successfully initiated on target TV.")

    def stream_local_file(self, file_path: str):
        # Start a local HTTP server and stream local disk video to TV
        if not os.path.isfile(file_path):
            print(f"[!] Error: Local file not found: {file_path}")
            return

        if not self.cast:
            print("[!] Not connected to TV.")
            return

        abs_path = os.path.abspath(file_path)
        video_dir = os.path.dirname(abs_path)
        video_file = os.path.basename(abs_path)

        # Get local PC IP address on the network
        local_ip = pychromecast.get_my_ip_address()
        
        # Switch working directory to serve the file
        os.chdir(video_dir)

        # Run light HTTP server on background thread
        handler = http.server.SimpleHTTPRequestHandler
        self.server = socketserver.TCPServer(("", self.port), handler)
        self.server_thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.server_thread.start()

        stream_url = f"http://{local_ip}:{self.port}/{video_file}"
        print(f"[*] Local HTTP Server listening at: {stream_url}")

        # Send local stream link to Chromecast
        self.play_remote_media(stream_url)

    def stop_and_disconnect(self):
        # Stop playing media, close Cast app, and release open network ports
        if self.cast:
            print("[*] Terminating media session and quitting active Cast app...")
            try:
                self.cast.media_controller.stop()
                self.cast.quit_app()
            except Exception as e:
                print(f"[!] Warning during session closure: {e}")

        if self.server:
            print("[*] Shutting down local HTTP server...")
            self.server.shutdown()
            self.server.server_close()

        if self.browser:
            pychromecast.discovery.stop_discovery(self.browser)

        print("[+] Session closed and resources freed successfully.")


def cli_menu():
    # CLI menu for direct manual testing
    print("=" * 50)
    print("   SmartTV-StreamController - Interactive CLI")
    print("=" * 50)

    target_ip = input("Enter Chromecast Target IP [Default: 192.168.0.23]: ").strip() or "192.168.0.23"
    controller = SmartTVController(chromecast_ip=target_ip)

    if not controller.connect():
        sys.exit(1)

    try:
        while True:
            print("\n--- Control Menu ---")
            print("1. Set Volume Level")
            print("2. Cast Remote Media URL")
            print("3. Stream Local Media File")
            print("4. Stop Playback & Exit Receiver App")
            print("5. Disconnect and Quit")
            
            choice = input("Select an option (1-5): ").strip()

            if choice == '1':
                vol = float(input("Enter volume value (0.0 to 1.0): "))
                controller.set_volume(vol)
            elif choice == '2':
                url = input("Enter direct media URL (.mp4/.mp3): ").strip()
                controller.play_remote_media(url)
            elif choice == '3':
                path = input("Enter full path to local media file: ").strip().strip('"')
                controller.stream_local_file(path)
            elif choice == '4':
                controller.stop_and_disconnect()
            elif choice == '5':
                controller.stop_and_disconnect()
                print("Exiting controller. Goodbye!")
                break
            else:
                print("Invalid entry. Please try again.")
    except KeyboardInterrupt:
        print("\n[!] Force exit detected.")
        controller.stop_and_disconnect()


if __name__ == "__main__":
    cli_menu()