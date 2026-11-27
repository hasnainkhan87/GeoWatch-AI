
import cv2
import numpy as np


def create_boundary(image):
    height, width = image.shape[:2]

    polygon = np.array([
        [int(width * 0.2), int(height * 0.2)],
        [int(width * 0.7), int(height * 0.2)],
        [int(width * 0.7), int(height * 0.7)],
        [int(width * 0.2), int(height * 0.7)]
    ], dtype=np.int32)

    return polygon


def draw_boundary(image, polygon):
    output = image.copy()

    cv2.polylines(
        output,
        [polygon],
        isClosed=True,
        color=(255, 0, 0),
        thickness=3
    )

    return output

def create_boundary_mask(image, polygon):
    height, width = image.shape[:2]

    mask = np.zeros((height, width), dtype=np.uint8)

    cv2.fillPoly(mask, [polygon], 255)

    return mask

def check_overlap(change_mask, boundary_mask):
    if change_mask.shape != boundary_mask.shape:
        raise ValueError("Mask dimensions do not match.")

    overlap_mask = cv2.bitwise_and(
        change_mask, boundary_mask
    )

    return overlap_mask

def calculate_overlap_percentage(overlap_mask, boundary_mask):

    total_boundary_pixels = cv2.countNonZero(boundary_mask)

    changed_pixels = cv2.countNonZero(overlap_mask)

    if total_boundary_pixels == 0:
        return 0, 0, 0.0

    percentage = (changed_pixels / total_boundary_pixels) * 100

    return total_boundary_pixels, changed_pixels, percentage

def generate_alert(percentage, threshold=5.0):

    if percentage == 0:
        return "No change detected"

    elif percentage < threshold:
        return "Minor change detected"

    else:
        return "Potential encroachment - Review required"

# Test the boundary functions

if __name__ == "__main__":
    image = cv2.imread("data/after.png")

    change_mask = cv2.imread(
        "data/change_mask.png",
        cv2.IMREAD_GRAYSCALE
    )

    if image is None or change_mask is None:
        print("Error: Image or change mask not found.")

    else:
        polygon = create_boundary(image)

        result = draw_boundary(image, polygon)

        boundary_mask = create_boundary_mask(image, polygon)

        overlap_mask = check_overlap(
            change_mask, boundary_mask
        )

        total, changed, percentage = calculate_overlap_percentage(
        overlap_mask, boundary_mask
        )

        print("\n--- Boundary Analysis ---")
        print("Total boundary pixels:", total)
        print("Changed pixels inside boundary:", changed)
        print(f"Percentage changed: {percentage:.2f}%")
        alert = generate_alert(percentage)

        print("Status:", alert)

        cv2.imwrite("data/boundary_output.png", result)
        cv2.imwrite("data/boundary_mask.png", boundary_mask)
        cv2.imwrite("data/overlap_mask.png", overlap_mask)

        cv2.imshow("Land Boundary",
                   cv2.resize(result, (500, 500)))

        cv2.imshow("Change Mask",
                   cv2.resize(change_mask, (500, 500)))

        cv2.imshow("Boundary Mask",
                   cv2.resize(boundary_mask, (500, 500)))

        cv2.imshow("Overlap Mask",
                   cv2.resize(overlap_mask, (500, 500)))

        cv2.waitKey(0)
        cv2.destroyAllWindows()
