
import cv2
import numpy as np


def add_salt_pepper_noise(image, density=0.10, seed=42):
    """
    Introduce salt-and-pepper noise into an image.
    """

    if image is None:
        raise ValueError("Input image cannot be empty.")

    if not 0 <= density <= 1:
        raise ValueError("Density must be between 0 and 1.")

    noisy_image = image.copy()

    rng = np.random.default_rng(seed)

    random_values = rng.random(image.shape[:2])

    salt_mask = random_values < (density / 2)
    pepper_mask = random_values > (1 - density / 2)

    noisy_image[salt_mask] = 255
    noisy_image[pepper_mask] = 0

    return noisy_image


def apply_median_filter_manual(image, kernel_size=3):
    """
    Manual NumPy implementation of median filtering.

    Supports grayscale and colour images.
    """

    # Validate image
    if image is None or image.size == 0:
        raise ValueError("Input image cannot be empty.")

    if image.ndim not in (2, 3):
        raise ValueError("Image must be grayscale or colour.")

    # Validate kernel size
    if not isinstance(kernel_size, int):
        raise TypeError("Kernel size must be an integer.")

    if kernel_size < 3 or kernel_size % 2 == 0:
        raise ValueError(
            "Kernel size must be an odd integer >= 3."
        )

    # Calculate padding
    padding = kernel_size // 2

    # Pad image boundaries by repeating edge pixels
    if image.ndim == 2:
        padded_image = np.pad(
            image,
            ((padding, padding), (padding, padding)),
            mode="edge"
        )
    else:
        padded_image = np.pad(
            image,
            ((padding, padding), (padding, padding), (0, 0)),
            mode="edge"
        )

    # Extract all neighbourhood windows
    windows = np.lib.stride_tricks.sliding_window_view(
        padded_image,
        window_shape=(kernel_size, kernel_size),
        axis=(0, 1)
    )

    # Calculate median independently for each pixel/channel
    median_values = np.median(
        windows,
        axis=(-2, -1)
    )

    # Restore original image data type
    return median_values.astype(image.dtype)


def calculate_mse(original, processed):
    """
    Calculate Mean Squared Error.
    """

    if original is None or processed is None:
        raise ValueError("Both images are required.")

    if original.shape != processed.shape:
        raise ValueError("Images must have matching dimensions.")

    original = original.astype(np.float64)
    processed = processed.astype(np.float64)

    mse = np.mean((original - processed) ** 2)

    return float(mse)



def apply_median_filter(image, kernel_size=3):
    """
    Apply median filtering using OpenCV.
    """

    if image is None or image.size == 0:
        raise ValueError("Input image cannot be empty.")

    if not isinstance(kernel_size, int) or isinstance(kernel_size, bool):
        raise TypeError("Kernel size must be an integer.")

    if kernel_size < 3 or kernel_size % 2 == 0:
        raise ValueError(
            "Kernel size must be an odd integer >= 3."
        )

    if image.ndim not in (2, 3):
        raise ValueError(
            "Image must be grayscale or colour."
        )

    return cv2.medianBlur(image, kernel_size)



def calculate_psnr(mse):
    """
    Calculate Peak Signal-to-Noise Ratio.
    """

    if mse < 0:
        raise ValueError("MSE cannot be negative.")

    if mse == 0:
        return float("inf")

    max_pixel_value = 255

    psnr = 10 * np.log10(
        (max_pixel_value ** 2) / mse
    )

    return float(psnr)
