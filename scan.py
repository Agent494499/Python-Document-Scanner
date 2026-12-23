
# Import necessary packages
from pyimagesearch.transform import four_point_transform
from skimage.filters import threshold_local

import numpy as np
import argparse
import cv2
import imutils


# Construct argument parser
ap = argparse.ArgumentParser()

ap.add_argument(
    "-i",
    "--image",
    required=True,
    help="Path to the image to be scanned"
)

args = vars(ap.parse_args())


# Load image and compute resize ratio
image = cv2.imread(args["image"])

if image is None:
    raise FileNotFoundError(f"Could not load image: {args['image']}")

ratio = image.shape[0] / 500.0

orig = image.copy()

# Resize image
image = imutils.resize(image, height=500)


# ==================================================
# STEP 1: Edge Detection
# ==================================================

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

gray = cv2.GaussianBlur(gray, (5, 5), 0)

edged = cv2.Canny(gray, 75, 200)

print("STEP 1: Edge Detection")

cv2.imshow("Image", image)
cv2.imshow("Edged", edged)

cv2.waitKey(0)
cv2.destroyAllWindows()


# ==================================================
# STEP 2: Find Contours
# ==================================================

cnts = cv2.findContours(
    edged.copy(),
    cv2.RETR_LIST,
    cv2.CHAIN_APPROX_SIMPLE
)

cnts = imutils.grab_contours(cnts)

# Keep the five largest contours
cnts = sorted(
    cnts,
    key=cv2.contourArea,
    reverse=True
)[:5]

screenCnt = None

# Loop over contours
for c in cnts:

    peri = cv2.arcLength(c, True)

    approx = cv2.approxPolyDP(
        c,
        0.02 * peri,
        True
    )

    # If the contour has four points,
    # assume that we have found the document
    if len(approx) == 4:
        screenCnt = approx
        break

if screenCnt is None:
    raise RuntimeError("Could not detect the document.")

# Display document outline
print("STEP 2: Find Contours")

cv2.drawContours(
    image,
    [screenCnt],
    -1,
    (0, 255, 0),
    2
)

cv2.imshow("Outline", image)

cv2.waitKey(0)
cv2.destroyAllWindows()


# ==================================================
# STEP 3: Apply Perspective Transform
# ==================================================

print("STEP 3: Apply Perspective Transform")

# Apply four-point perspective transformation
warped = four_point_transform(
    orig,
    screenCnt.reshape(4, 2) * ratio
)

# Convert warped image to grayscale
warped = cv2.cvtColor(
    warped,
    cv2.COLOR_BGR2GRAY
)

# Apply adaptive thresholding
T = threshold_local(
    warped,
    11,
    offset=10,
    method="gaussian"
)

warped = (warped > T).astype("uint8") * 255

# Display original and scanned images
cv2.imshow(
    "Original",
    imutils.resize(orig, height=650)
)

cv2.imshow(
    "Scanned",
    imutils.resize(warped, height=650)
)

cv2.waitKey(0)
cv2.destroyAllWindows()
