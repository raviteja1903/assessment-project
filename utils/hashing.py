import hashlib

def sha256_hash(data):

    if isinstance(data, str):
        data = data.encode()

    return hashlib.sha256(data).hexdigest()


def md5_hash(data):

    if isinstance(data, str):
        data = data.encode()

    return hashlib.md5(data).hexdigest()