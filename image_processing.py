import cv2


def load_image(path):
    """Load an image from disk using OpenCV.

    Input : path (str) - location of the image file
    Output: image as a NumPy array (BGR colour order)
    Raises: FileNotFoundError if the file cannot be read as an image
    """
    image = cv2.imread(path)
    if image is None:
        raise FileNotFoundError(
            f"Could not load image at '{path}'. "
            "Check the path and that the file is a valid image."
        )
    return image


def check_same_size(image_a, image_b):
    """Check whether two images have identical height, width and channels.

    Input : two images (NumPy arrays)
    Output: (is_same, message)
            is_same - True or False
            message - a human-readable explanation
    """
    if image_a.shape == image_b.shape:
        h, w = image_a.shape[:2]
        return True, f"Both images are {w} x {h} pixels."
    h1, w1 = image_a.shape[:2]
    h2, w2 = image_b.shape[:2]
    return False, f"Size mismatch: before is {w1}x{h1}, after is {w2}x{h2}."

def preprocess(image, blur_size=5):
    """Convert an image to grayscale and apply a light blur.

    Input : image     - BGR image (NumPy array)
            blur_size - size of the blur window; must be an odd number
    Output: grayscale, blurred image (2D NumPy array)
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (blur_size, blur_size), 0)
    return blurred


def compute_difference(before, after, blur_size=5):
    """Compute the absolute pixel difference between two images.

    Input : before, after - BGR images of the same size
            blur_size     - blur window size (odd number)
    Output: difference image (2D array, values 0-255).
            Bright pixels = bigger change.
    """
    before_prepared = preprocess(before, blur_size)
    after_prepared = preprocess(after, blur_size)
    return cv2.absdiff(before_prepared, after_prepared)

def create_change_mask(difference, threshold=40):
    """Turn a difference image into a binary change mask.

    Input : difference - 2D difference image (values 0-255)
            threshold  - pixels brighter than this count as "changed"
    Output: mask (2D array) with values 0 (no change) or 255 (change)
    """
    _, mask = cv2.threshold(difference, threshold, 255, cv2.THRESH_BINARY)
    return mask


def clean_mask(mask, kernel_size=5):
    """Remove small noise dots
      and fill small holes in a change mask.

    Input : mask        - binary mask (values 0 or 255)
            kernel_size - size of the cleaning window (odd number)
    Output: cleaned mask
    """
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size))
    opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)    # removes small white dots
    closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)  # fills small black holes
    return closed

def filter_small_regions(mask, min_area=500, join_size=15):
    """Join nearby changed pixels, then drop regions that are too small.

    Input : mask      - binary mask (values 0 or 255)
            min_area  - regions with fewer pixels than this are removed
            join_size - size of the window used to merge nearby pieces
    Output: filtered mask (values 0 or 255)
    """
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (join_size, join_size))
    joined = cv2.dilate(mask, kernel)

    count, labels, stats, _ = cv2.connectedComponentsWithStats(joined, connectivity=8)

    filtered = mask.copy() * 0
    for i in range(1, count):  # label 0 is the background
        if stats[i, cv2.CC_STAT_AREA] >= min_area:
            filtered[labels == i] = 255

    return filtered

def highlight_changes(image, mask, colour=(0, 0, 255), alpha=0.5):
    """Paint changed regions on top of an image.

    Input : image  - BGR image (NumPy array)
            mask   - binary mask (values 0 or 255), same height and width
            colour - BGR colour used for highlighting (default red)
            alpha  - strength of the colour, 0 (invisible) to 1 (solid)
    Output: new BGR image with the changes highlighted, and
            red outlines drawn around each changed region
    """
    result = image.copy()

    # Semi-transparent red fill inside changed regions
    overlay = image.copy()
    overlay[mask == 255] = colour
    result = cv2.addWeighted(overlay, alpha, image, 1 - alpha, 0)

    # Solid outline around each region
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(result, contours, -1, colour, 2)

    return result