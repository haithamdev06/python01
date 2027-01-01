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
    """Test ft_load with a valid image and with invalid inputs."""
    for path in ("animal.jpeg", "landscape.jpg", "load_image.py", 123):
        print(f"--- {path} ---")
        try:
            print(ft_load(path))
        except (TypeError, ValueError) as err:
            print(f"{type(err).__name__}: {err}")


if __name__ == "__main__":
    main()
