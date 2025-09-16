from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes


def encrypt_message(public_key_pem: str, message: str) -> bytes:
    """Шифрует строку message публичным ключом в формате PEM."""
    public_key = serialization.load_pem_public_key(public_key_pem.encode())
    encrypted = public_key.encrypt(
        message.encode(),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return encrypted


def decrypt_message(private_key_pem: str, encrypted: bytes) -> str:
    """Расшифровывает ciphertext приватным ключом в формате PEM."""
    private_key = serialization.load_pem_private_key(
        private_key_pem.encode(),
        password=None
    )
    decrypted = private_key.decrypt(
        encrypted,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return decrypted.decode()
