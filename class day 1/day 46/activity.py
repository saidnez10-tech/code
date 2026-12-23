import cv2
import numpy as np
import matplotlib.pyplot as plt


def display_image(image, title="Image"):
    plt.figure(figsize=(8, 6))
    if image.ndim == 2:
        plt.imshow(image, cmap="gray", vmin=0, vmax=255)
    else:
        plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    plt.title(title)
    plt.axis("off")
    plt.show()


def ask_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def ask_kernel_size():
    while True:
        size = ask_int("Enter kernel size (odd number, 3 or more): ")
        if size >= 3 and size % 2 == 1:
            return size
        print("The kernel size must be odd and at least 3.")


def interactive_edge_detection(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print(f"Could not read the image: {image_path}")
        return

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display_image(gray_image, "Grayscale Image")

    while True:
        print("\nChoose an operation:")
        print("1. Sobel Edge Detection")
        print("2. Canny Edge Detection")
        print("3. Laplacian Edge Detection")
        print("4. Gaussian Smoothing")
        print("5. Median Filtering")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            sobel_x = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=5)
            sobel_y = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=5)
            combined = cv2.bitwise_or(cv2.convertScaleAbs(sobel_x),
                                      cv2.convertScaleAbs(sobel_y))
            display_image(combined, "Sobel Edge Detection")
        elif choice == "2":
            lower = ask_int("Enter lower threshold: ")
            upper = ask_int("Enter upper threshold: ")
            display_image(cv2.Canny(gray_image, lower, upper),
                          "Canny Edge Detection")
        elif choice == "3":
            laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
            display_image(cv2.convertScaleAbs(laplacian),
                          "Laplacian Edge Detection")
        elif choice == "4":
            size = ask_kernel_size()
            display_image(cv2.GaussianBlur(gray_image, (size, size), 0),
                          "Gaussian Smoothing")
        elif choice == "5":
            size = ask_kernel_size()
            display_image(cv2.medianBlur(gray_image, size),
                          "Median Filtering")
        elif choice == "6":
            print("Exiting.")
            break
        else:
            print("Invalid choice, please enter a number from 1 to 6.")


if __name__ == "__main__":
    interactive_edge_detection(
        "C:/Users/User/Downloads/Skeleton-Knife-Case-Hardened-Blue-Gem-403.jpg"
    )