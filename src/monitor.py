import time
from pathlib import Path
from watchdog.observers import Observer
from src.handler import FileEventHandler

class Monitor:
    """
    Continuously monitors a directory (e.g., USB) for new or modified files.
    """
    WATCH_PATH = r"F:\\"  # Replace with your actual USB drive letter

    def __init__(self, crypto, watch_dir=None):
        self.crypto = crypto
        self.watch_dir = Path(watch_dir or self.WATCH_PATH)
        self.observer = Observer()
        self.watch_dir.mkdir(parents=True, exist_ok=True)

    def start(self):
        event_handler = FileEventHandler(self.crypto, self.watch_dir)
        self.observer.schedule(event_handler, str(self.watch_dir), recursive=False)
        self.observer.start()
        print(f"[INFO] Monitoring started in: {self.watch_dir}")

        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.stop()

    def stop(self):
        self.observer.stop()
        self.observer.join()
        print("[INFO] Monitoring stopped.")
