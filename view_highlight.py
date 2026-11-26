import cv2
import numpy as np

from image_processing import (
    load_image,
    check_same_size,
    compute_difference,
    create_change_mask,
    clean_mask,
    filter_small_regions,
    highlight_changes,
)

THRESHOLD = 80

before = load_image("data/before.png")
after = load_image("data/after.png")

same, message = check_same_size(before, after)
print(message)

if same:
    diff = compute_difference(before, after)
    mask = create_change_mask(diff, THRESHOLD)
    mask = clean_mask(mask)
    mask = filter_small_regions(mask, min_area=1500, join_size=15)

    highlighted = highlight_changes(after, mask)
    cv2.imwrite("data/highlighted.png", highlighted)
    print("Saved data/highlighted.png")
else:
    print("Fix the sizes before continuing.")