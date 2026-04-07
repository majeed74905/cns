from cryptography.hazmat.primitives.asymmetric import rsa, padding 
from cryptography.hazmat.primitives import hashes  
private_key = rsa.generate_private_key( 
    public_exponent=65537, 
    key_size=2048 
)  
public_key = private_key.public_key()  
message = b"This is a message to be signed" 
hash_algorithm = hashes.SHA256() 
hash_object = hashes.Hash(hash_algorithm) 
hash_object.update(message) 
digest = hash_object.finalize() 
signature = private_key.sign( 
    digest, 
    padding.PKCS1v15(), 
    hashes.SHA256() 
) 
try: 
    public_key.verify( 
        signature, 
        digest, 
        padding.PKCS1v15(), 
        hashes.SHA256() 
    ) 
    print("The signature is valid.") 
except: 
    print("The signature is not valid.")
