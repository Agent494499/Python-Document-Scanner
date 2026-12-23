
# Import necessary packages
import numpy as np
import cv2
import argparse
import ast


# --------------------------------------------------
# 1. Order the four points
# --------------------------------------------------

def order_points(pts):

    # Create an empty array to store ordered coordinates
    rect = np.zeros((4, 2), dtype="float32")

    # Calculate the sum of x and y coordinates
    s = pts.sum(axis=1)

    # Top-left: smallest sum
    rect[0] = pts[np.argmin(s)]

    # Bottom-right: largest sum
    rect[2] = pts[np.argmax(s)]

    # Calculate the difference between y and x
    diff = np.diff(pts, axis=1)

    # Top-right: smallest difference
    rect[1] = pts[np.argmin(diff)]

    # Bottom-left: largest difference
    rect[3] = pts[np.argmax(diff)]

    return rect


# --------------------------------------------------
# 2. Apply four-point perspective transformation
# --------------------------------------------------

def four_point_transform(image, pts):

    # Order the points consistently
    rect = order_points(pts)

    (tl, tr, br, bl) = rect

    # Calculate the width of the transformed image
    widthA = np.sqrt(
        ((br[0] - bl[0]) ** 2) +
        ((br[1] - bl[1]) ** 2)
    )

    widthB = np.sqrt(
        ((tr[0] - tl[0]) ** 2) +
        ((tr[1] - tl[1]) ** 2)
    )

    maxWidth = max(int(widthA), int(widthB))

    # Calculate the height of the transformed image
    heightA = np.sqrt(
        ((tr[0] - br[0]) ** 2) +
        ((tr[1] - br[1]) ** 2)
    )

    heightB = np.sqrt(
        ((tl[0] - bl[0]) ** 2) +
        ((tl[1] - bl[1]) ** 2)
    )

    maxHeight = max(int(heightA), int(heightB))

    # Define destination points
    dst = np.array([
        [0, 0],
        [maxWidth - 1, 0],
        [maxWidth - 1, maxHeight - 1],
        [0, maxHeight - 1]
    ], dtype="float32")

    # Calculate perspective transformation matrix
    M = cv2.getPerspectiveTransform(rect, dst)

    # Apply perspective transformation
    warped = cv2.warpPerspective(
        image,
        M,
        (maxWidth, maxHeight)
    )

    return warped


