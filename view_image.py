import cv2
import numpy as np

from image_processing import load_image, check_same_size

before = load_image("data/before.png")
after = load_image("data/after.png")

same, message = check_same_size(before, after)
print(message)

if same:
    side_by_side = np.hstack((before, after))
    cv2.imwrite("data/side_by_side.png", side_by_side)
    print("Saved data/side_by_side.png")

    # Scale down for display if the combined image is very wide
    scale = min(1.0, 1400 / side_by_side.shape[1])
    preview = cv2.resize(side_by_side, None, fx=scale, fy=scale)
    cv2.imshow("Before (left) | After (right)", preview)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Fix the sizes before continuing.")