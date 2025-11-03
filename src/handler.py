from pathlib import Path
from watchdog.events import FileSystemEventHandler

class FileEventHandler(FileSystemEventHandler):
    """
    Handles new or modified files in a monitored directory.
    Automatically encrypts them using the provided crypto object.
    """

    def __init__(self, crypto, watch_dir):
        super().__init__()
        self.crypto = crypto
        self.watch_dir = Path(watch_dir)
        self.output_dir = self.watch_dir / "Encrypted_Files"
        self.output_dir.mkdir(exist_ok=True)

    def on_created(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        if file_path.suffix == ".enc":
            return

        print(f"[+] New file detected: {file_path.name}")
        try:
            # ✅ Pass only the directory, not a file path
            encrypted_path = self.crypto.encrypt_file(file_path, self.output_dir)
            print(f"[✓] Encrypted -> {encrypted_path}")
        except Exception as e:
            print(f"[!] Encryption failed: {e}")

    def on_modified(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)

        if file_path.suffix == ".enc":
            return

        print(f"[~] File modified: {file_path.name}")
        try:
            # ✅ Same fix here
            encrypted_path = self.crypto.encrypt_file(file_path, self.output_dir)
            print(f"[✓] Re-encrypted -> {encrypted_path}")
        except Exception as e:
            print(f"[!] Re-encryption failed: {e}")
