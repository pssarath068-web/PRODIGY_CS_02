from PIL import Image
import numpy as np

def encrypt_image(image_path, key):
    img = Image.open(image_path)
    arr = np.array(img).astype(np.int16)

    # Encrypt: shift values
    encrypted = (arr + key) % 256

    # Shuffle pixels
    np.random.seed(key)
    np.random.shuffle(encrypted)

    Image.fromarray(encrypted.astype('uint8')).save("encrypted.png")
    print("Encrypted → encrypted.png")


def decrypt_image(image_path, key):
    img = Image.open(image_path)
    arr = np.array(img).astype(np.int16)

    # Reverse shuffle
    np.random.seed(key)
    indices = np.arange(len(arr))
    np.random.shuffle(indices)

    unshuffled = np.zeros_like(arr)
    unshuffled[indices] = arr

    # Reverse shift
    decrypted = (unshuffled - key) % 256

    Image.fromarray(decrypted.astype('uint8')).save("decrypted.png")
    print("Decrypted → decrypted.png")


# Run
encrypt_image("input.png", 50)
decrypt_image("encrypted.png", 50)
