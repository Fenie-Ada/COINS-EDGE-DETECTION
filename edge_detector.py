# This script demonstrates the use of the Canny edge detection algorithm using OpenCV.

# Import standard libraries
import cv2


# Load the image, convert it to grayscale, and apply Gaussian blur for noise reduction 
coins = cv2.imread("images/canadian_coins.png", 0)
coins_blurred = cv2.GaussianBlur(coins, (1,1), 0)


# Show the original and blurred images for comparison
cv2.imshow("Original", coins)
cv2.imshow("Blurred", coins_blurred)


# Compute edge maps with varying thresholds ('wide', 'mid-range', 'tight') using the Canny algorithm
wide = cv2.Canny(coins_blurred, 10, 200)
mid = cv2.Canny(coins_blurred, 30, 150)
tight = cv2.Canny(coins_blurred, 240, 250)


# Show the computed edge maps
cv2.imshow("Wide Edge Map", wide)
cv2.imshow("Mid Edge Map", mid)
cv2.imshow("Tight Edge Map", tight)
cv2.waitKey(0)