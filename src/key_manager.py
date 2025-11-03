import os
from pathlib import Path
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet
import base64

# File paths for storing encrypted key and salt
KEYSTORE = Path.home() / '.secure_usb.key'
SALTFILE = Path.home() / '.secure_usb.salt'


def _derive(password: str, salt: bytes) -> bytes:
    """
    Derive a 32-byte key from a password using PBKDF2 with SHA-256.
    The derived key is then base64-encoded for Fernet compatibility.
    """
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=390000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))


def init_key(password: str):
    """
    Initialize a new Fernet key protected by a password.
    Stores the encrypted symmetric key and the salt to files.
    """
    salt = os.urandom(16)
    pwd_key = _derive(password, salt)
    sym = Fernet.generate_key()  # Random symmetric key for data encryption
    protector = Fernet(pwd_key)
    encrypted = protector.encrypt(sym)

    with open(KEYSTORE, 'wb') as f:
        f.write(encrypted)
    with open(SALTFILE, 'wb') as f:
        f.write(salt)


def load_sym_key(password: str) -> bytes:
    """
    Load and decrypt the symmetric key using the provided password.
    Raises FileNotFoundError if the key or salt files are missing.
    """
    if not KEYSTORE.exists() or not SALTFILE.exists():
        raise FileNotFoundError('Keystore missing; run init-key first.')

    salt = open(SALTFILE, 'rb').read()
    pwd_key = _derive(password, salt)
    protector = Fernet(pwd_key)
    encrypted = open(KEYSTORE, 'rb').read()
    return protector.decrypt(encrypted)
