import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def ft_crop(img: np.ndarray) -> np.ndarray:
    """Cut a 400x400 square out of the image, keeping a single channel."""
    square = img[100:500, 450:850, :1]
    if square.shape != (400, 400, 1):
        raise ValueError("Image is too small, need at least 850x500 pixels.")
    return square


def ft_transpose(square: np.ndarray) -> np.ndarray:
    """Swap the rows and columns of a (height, width, 1) array by hand."""
    height, width, _ = square.shape
    transposed = np.empty((width, height), dtype=square.dtype)
    for y in range(height):
        for x in range(width):
            transposed[x, y] = square[y, x, 0]
    return transposed


def main():
    """Load animal.jpeg, crop a square, transpose it and display it."""
    try:
        square = ft_crop(ft_load("animal.jpeg"))
        print(f"The shape of image is: {square.shape}")
        print(square)

        transposed = ft_transpose(square)
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)

        plt.imshow(transposed, cmap="gray")
        plt.show()
    except Exception as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
