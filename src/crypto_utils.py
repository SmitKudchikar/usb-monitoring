from cryptography.fernet import Fernet
from pathlib import Path

class FernetCrypto:
    """
    Provides methods to encrypt and decrypt files using a Fernet key.
    """

    def __init__(self, key: bytes):
        self.fernet = Fernet(key)

    def encrypt_file(self, file_path: str, out_dir: str = None):
        file_path = Path(file_path)
        out_dir = Path(out_dir) if out_dir else file_path.parent
        out_file = out_dir / f"{file_path.name}.enc"

        with open(file_path, "rb") as f:
            data = f.read()

        encrypted = self.fernet.encrypt(data)

        with open(out_file, "wb") as f:
            f.write(encrypted)

        return out_file

    def decrypt_file(self, file_path: str, out_dir: str = None):
        file_path = Path(file_path)
        out_dir = Path(out_dir) if out_dir else file_path.parent

        if not file_path.suffix == ".enc":
            raise ValueError("File must have .enc extension for decryption")

        with open(file_path, "rb") as f:
            encrypted_data = f.read()

        decrypted_data = self.fernet.decrypt(encrypted_data)
        out_file = out_dir / file_path.stem

        with open(out_file, "wb") as f:
            f.write(decrypted_data)

        return out_file
