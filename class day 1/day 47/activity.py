# ==========================================
# PROJECT: IMAGE COLOR FILTER APPLICATION
# ==========================================

# Step 1: Import required libraries
# Import OpenCV and NumPy for image processing.
import cv2
import numpy as np


# Step 2: Define the color filter function
# Create a function to apply different filters to the image.
def apply_color_filter(image, filter_type):

    # Create a copy of the original image
    filtered_image = image.copy()

    # TODO: Add conditions for different color filters
    if filter_type == "red_tint":
        # Apply red tint filter
        filtered_image[:, :, 2] = np.clip(filtered_image[:, :, 2] * 1.5, 0, 255)
    elif filter_type == "blue_tint":
        # Apply blue tint filter
        filtered_image[:, :, 0] = np.clip(filtered_image[:, :, 0] * 1.5, 0, 255)
    elif filter_type == "green_tint":
        # Apply green tint filter
        filtered_image[:, :, 1] = np.clip(filtered_image[:, :, 1] * 1.5, 0, 255)
    elif filter_type == "increase_red":
        # Increase red intensity
        filtered_image[:, :, 2] = np.clip(filtered_image[:, :, 2] * 1.2, 0, 255)
    elif filter_type == "decrease_blue":
        # Decrease blue intensity
        filtered_image[:, :, 0] = np.clip(filtered_image[:, :, 0] * 0.8, 0, 255)
    return filtered_image


# Step 3: Load the image
# Provide the path of the image you want to edit.
image_path = "C:/Users/User/Downloads/Skeleton-Knife-Case-Hardened-Blue-Gem-403.jpg"
image = cv2.imread(image_path)


# Step 4: Check if the image is loaded successfully
if image is None:
    print("Error: Image not found!")

else:

    # Step 5: Set the default filter
    filter_type = "original"

    # Step 6: Display keyboard instructions
    print("Press the following keys to apply filters:")
    print("r - Red Tint")
    print("b - Blue Tint")
    print("g - Green Tint")
    print("i - Increase Red Intensity")
    print("d - Decrease Blue Intensity")
    print("q - Quit")

    # Step 7: Create the main application loop
    while True:

        # Step 8: Apply the selected filter
        filtered_image = apply_color_filter(image, filter_type)

        # Step 9: Display the filtered image
        cv2.imshow("Filtered Image", filtered_image)

        # Step 10: Capture keyboard input
        key = cv2.waitKey(0) & 0xFF

        # Step 11: Select a filter based on the pressed key
        if key == ord('r'):
            filter_type = "red_tint"

        elif key == ord('b'):
            filter_type = "blue_tint"

        elif key == ord('g'):
            filter_type = "green_tint"

        elif key == ord('i'):
            filter_type = "increase_red"

        elif key == ord('d'):
            filter_type = "decrease_blue"

        # Step 12: Exit the application
        elif key == ord('q'):
            print("Exiting application...")
            break

        else:
            print("Invalid key! Please try again.")

    # Step 13: Close all OpenCV windows
    cv2.destroyAllWindows()
