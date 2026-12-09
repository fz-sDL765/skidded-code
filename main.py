import os
import random
import secrets
import zlib
import base64
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

def enc(source_code):
    if isinstance(source_code, bytes):
        source_code = source_code.decode("utf-8", errors="ignore")
    
    
    compressed = zlib.compress(source_code.encode())
    
    key = secrets.token_bytes(32)
    nonce = secrets.token_bytes(12)
    cipher = ChaCha20Poly1305(key)
    ciphertext = cipher.encrypt(nonce, compressed, b"")
    
  
    key_b64 = base64.b64encode(key).decode()
    nonce_b64 = base64.b64encode(nonce).decode()
    data_b64 = base64.b64encode(ciphertext).decode()
    
    
    anti_debug = """
if ctypes.windll.kernel32.IsDebuggerPresent():
    time.sleep(random.randint(30, 60))
    exit()
"""
    
    
    folkcode2 = f'''import base64, zlib, ctypes, time, random
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

{anti_debug}

_key = base64.b64decode("{key_b64}")
_nonce = base64.b64decode("{nonce_b64}")
_data = base64.b64decode("{data_b64}")

_cipher = ChaCha20Poly1305(_key)
_plaintext = _cipher.decrypt(_nonce, _data, b"")
exec(zlib.decompress(_plaintext))
'''
    return folkcode2

if __name__ == "__main__":
    source_file = input("enter source file path: ")
    output_file = input("enter output files name: ")
    
    with open(source_file, "rb") as f:
        code = f.read()
    
    packed = enc(code)
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(packed)
    
    print(" [+] SHITTY ENCRYPTER WON AGAIN EZ")
