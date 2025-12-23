import hashlib

def crack(hash):

    for i in range(100000):

        pin = f"{i:05}"

        calculated_hash = hashlib.md5(pin.encode()).hexdigest()

        if calculated_hash == hash:
            return pin

    return ""
