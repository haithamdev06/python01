import numpy as np
from PIL import Image


def ft_load(path: str) -> np.ndarray:
    """Load an image, print its shape, and return its RGB pixel array."""
    if not isinstance(path, str):
        raise TypeError("Path must be a string.")

    try:
        with Image.open(path) as img:
            if img.format not in ("JPEG", "JPG"):
                raise ValueError("Only JPG and JPEG formats are supported.")
            rgb_img = img.convert("RGB")
            arr = np.array(rgb_img)
    except Exception as err:
        raise ValueError(f"Failed to load image: {err}") from err

    print(f"The shape of image is: {arr.shape}")
    return arr

def main():
    print("--- Test 1: Valid JPEG ---")
    print(ft_load("test.jpg"))

    print("\n--- Test 2: Missing file ---")
    try:
        ft_load("does_not_exist.jpg")
    except Exception as e:
        print(f"Caught expected error: {e}")

    print("\n--- Test 3: Wrong type ---")
    try:
        ft_load(123)
    except Exception as e:
        print(f"Caught expected error: {e}")


if __name__ == "__main__":
    main()
