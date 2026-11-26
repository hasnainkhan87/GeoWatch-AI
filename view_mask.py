import cv2
import numpy as np

from image_processing import (
    load_image,
    check_same_size,
    compute_difference,
    create_change_mask,
    clean_mask,
    filter_small_regions,
)

THRESHOLD = 80  # try 80, 100, 120 and compare

before = load_image("data/before.png")
after = load_image("data/after.png")

same, message = check_same_size(before, after)
print(message)

if same:
    diff = compute_difference(before, after)
    mask = create_change_mask(diff, THRESHOLD)
    cleaned = clean_mask(mask)
    cleaned = filter_small_regions(cleaned, min_area=1500, join_size=15)

    changed = int(np.count_nonzero(cleaned))
    print(f"Threshold used      : {THRESHOLD}")
    print(f"Changed pixels      : {changed}")
    print(f"Percent changed     : {changed / cleaned.size * 100:.2f}%")

    # Save the mask, and one combined picture: after | raw mask | cleaned mask
    cv2.imwrite("data/change_mask.png", cleaned)
    raw_colour = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    clean_colour = cv2.cvtColor(cleaned, cv2.COLOR_GRAY2BGR)
    combined = np.hstack((after, raw_colour, clean_colour))
    cv2.imwrite("data/mask_preview.png", combined)
    print("Saved data/change_mask.png and data/mask_preview.png")
else:
    print("Fix the sizes before continuing.")