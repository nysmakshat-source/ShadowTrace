import hashlib
import os

def calculate_sha256(file_path):
    if not os.path.isfile(file_path):
        raise FileNotFoundError('Error! File does not exist.')

    sha256= hashlib.sha256()

    with open(file_path, 'rb') as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()