import matplotlib.pyplot as plt
import numpy as np
from load_image import ft_load


def check_image(array: np.ndarray) -> None:
    """Raise an error if the array is not an 8-bit RGB image."""
    if not isinstance(array, np.ndarray) or array.dtype != np.uint8:
        raise TypeError("Image must be a numpy array of uint8.")
    if array.ndim != 3 or array.shape[2] != 3:
        raise ValueError("Image must have the shape (height, width, 3).")


def display(array: np.ndarray, title: str) -> None:
    """Display an image with a title."""
    plt.imshow(array)
    plt.title(title)
    plt.show()


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Inverts the color of the image received."""
    check_image(array)
    result = 255 - array
    display(result, "Invert")
    return result


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keeps only the red channel of the image received."""
    check_image(array)
    result = array.copy()
    result[:, :, 1] = array[:, :, 1] * 0
    result[:, :, 2] = array[:, :, 2] * 0
    display(result, "Red")
    return result


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keeps only the green channel of the image received."""
    check_image(array)
    result = array.copy()
    result[:, :, 0] = array[:, :, 0] - array[:, :, 0]
    result[:, :, 2] = array[:, :, 2] - array[:, :, 2]
    display(result, "Green")
    return result


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keeps only the blue channel of the image received."""
    check_image(array)
    result = array.copy()
    result[:, :, 0] = 0
    result[:, :, 1] = 0
    display(result, "Blue")
    return result


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Turns the image received into shades of grey."""
    check_image(array)
    result = array.copy()
    result[:] = array.sum(axis=2, keepdims=True) / 3
    display(result, "Grey")
    return result


def main():
    """Load landscape.jpg and display it through every filter."""
    try:
        array = ft_load("landscape.jpg")
        print(array)
        for ft_filter in (ft_invert, ft_red, ft_green, ft_blue, ft_grey):
            ft_filter(array)
            print(ft_filter.__doc__)
    except Exception as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
