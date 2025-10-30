import pathlib, os
from pathlib import Path
from cryptography.fernet import Fernet

def decrypt_with_fernet(folder: pathlib.Path, key: bytes):
    try:
        f = Fernet(key)
        # decrypted = []
        # for p in sorted(folder.glob("*.locked")):
        #     token = p.read_bytes()
        #     dec = f.decrypt(token)
        #     origname = p.with_suffix("")
        #     origname.write_bytes(dec)
        #     p.unlink()
            
        for (root, dirs, files) in os.walk(folder):
            for file in files:
                print(f"{root}/{file}")
                path = Path(f"{root}/{file}")
                if path.suffix == ".locked":
                    token = path.read_bytes()
                    dec = f.decrypt(token)
                    origname = path.with_suffix("")
                    origname.write_bytes(dec)
                    path.unlink()
                    # decrypted.append(origname)
        delete_key(folder)            
        return True
        # return decrypted
    except Exception as e:
        return False

def delete_key(folder: pathlib.Path):
    (folder / "decrypt.key").unlink()
    (folder / "README.txt").unlink()