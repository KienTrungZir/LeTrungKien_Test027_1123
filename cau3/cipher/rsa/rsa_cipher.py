import rsa
import os

class RSACipher:
    def __init__(self):
        self.keys_dir = os.path.join(os.path.dirname(__file__), 'keys')
        os.makedirs(self.keys_dir, exist_ok=True)
        self.private_key_path = os.path.join(self.keys_dir, 'private.pem')
        self.public_key_path = os.path.join(self.keys_dir, 'public.pem')

    def generate_keys(self):
        public_key, private_key = rsa.newkeys(1024)
        with open(self.private_key_path, 'wb') as f:
            f.write(private_key.save_pkcs1('PEM'))
        with open(self.public_key_path, 'wb') as f:
            f.write(public_key.save_pkcs1('PEM'))

    def load_keys(self):
        with open(self.private_key_path, 'rb') as f:
            private_key = rsa.PrivateKey.load_pkcs1(f.read())
        with open(self.public_key_path, 'rb') as f:
            public_key = rsa.PublicKey.load_pkcs1(f.read())
        return private_key, public_key

    def encrypt(self, message: str, key) -> bytes:
        return rsa.encrypt(message.encode('utf-8'), key)

    def decrypt(self, ciphertext: bytes, key) -> str:
        return rsa.decrypt(ciphertext, key).decode('utf-8')

    def sign(self, message: str, private_key) -> bytes:
        return rsa.sign(message.encode('utf-8'), private_key, 'SHA-256')

    def verify(self, message: str, signature: bytes, public_key) -> bool:
        try:
            rsa.verify(message.encode('utf-8'), signature, public_key)
            return True
        except rsa.VerificationError:
            return False
