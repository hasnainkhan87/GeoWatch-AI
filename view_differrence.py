import cv2
import numpy as np

from image_processing import load_image, check_same_size, compute_difference

before = load_image("data/before.png")
after = load_image("data/after.png")

same, message = check_same_size(before, after)
print(message)

if same:
    diff = compute_difference(before, after)

    print("Difference image shape:", diff.shape)
    print("Smallest difference   :", diff.min())
    print("Largest difference    :", diff.max())
    print("Average difference    :", round(float(diff.mean()), 2))

    cv2.imwrite("data/difference.png", diff)
    print("Saved data/difference.png")

    # Show: before | after | difference (difference converted to 3 channels so it can be joined)
    diff_colour = cv2.cvtColor(diff, cv2.COLOR_GRAY2BGR)
    combined = np.hstack((before, after, diff_colour))
    scale = min(1.0, 1500 / combined.shape[1])
    preview = cv2.resize(combined, None, fx=scale, fy=scale)
    cv2.imshow("Before | After | Difference", preview)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Fix the sizes before continuing.")