import matplotlib.pyplot as plt
from load_image import ft_load


def main():
    """Load animal.jpeg, slice a 400x400 region, and display it."""
    try:
        img = ft_load("animal.jpeg")
        print(img)

        zoomed = img[100:500, 450:850, :1]

        print(f"New shape after slicing: {zoomed.shape}")
        print(zoomed)

        plt.imshow(zoomed, cmap="gray")
        plt.show()
    except Exception as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
