import argparse
import sys
import base64
import config
from crypto_utils import encrypt_message, decrypt_message

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Шифратор/дешифратор сообщений")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--encrypt", action="store_true", help="Зашифровать сообщение")
    group.add_argument("--decrypt", action="store_true", help="Расшифровать сообщение")
    parser.add_argument("text", help="Текст для шифрования или base64 для расшифровки")

    args = parser.parse_args()

    if args.encrypt:
        encrypted = encrypt_message(config.PUBLIC_KEY, args.text)
        print(base64.b64encode(encrypted).decode())  # выводим в base64, удобно передавать
    elif args.decrypt:
        try:
            ciphertext = base64.b64decode(args.text.encode())
        except Exception as e:
            print("Ошибка: введи корректный base64-шифротекст", file=sys.stderr)
            sys.exit(1)
        decrypted = decrypt_message(config.PRIVATE_KEY, ciphertext)
        print(decrypted)
