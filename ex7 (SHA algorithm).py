import hashlib
def hash_message_sha256(message):
    sha256_hash = hashlib.sha256()
    sha256_hash.update(message.encode('utf-8'))
    return sha256_hash.hexdigest()
def hash_message_sha1(message):
    sha1_hash = hashlib.sha1()
    sha1_hash.update(message.encode('utf-8'))
    return sha1_hash.hexdigest()
def main():
    message = "This is a sample message to hash"
    sha256_hash = hash_message_sha256(message)
    print(f"SHA-256 Hash: {sha256_hash}")
    sha1_hash = hash_message_sha1(message)
    print(f"SHA-1 Hash: {sha1_hash}")
if __name__ == "__main__":
    main()
    
