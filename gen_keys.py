from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

def generate_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    public_key = private_key.public_key()

    pem_private = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    )

    pem_public = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    return pem_private.decode(), pem_public.decode()


if __name__ == "__main__":
    priv, pub = generate_keys()
    print("----- Скопируй это в config.py -----\n")
    print("PRIVATE_KEY = '''")
    print(priv.strip())
    print("'''\n")
    print("PUBLIC_KEY = '''")
    print(pub.strip())
    print("'''")
