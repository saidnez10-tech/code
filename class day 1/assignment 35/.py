import cv2
import matplotlib.pyplot as plt
image_path = "C:/Users/User/Downloads/images (2).jpg"  # User-provided image path

image = cv2.imread(image_path)
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
height,width,channels=image_rgb.shape
rect1_width, rect1_height = 150, 350

top_left1 = (369, 77)  # Fixed 20 pixels padding from top-left

bottom_right1 = (top_left1[0] + rect1_width, top_left1[1] + rect1_height)

cv2.rectangle(image_rgb, top_left1, bottom_right1, (0, 255, 255), 3)  # Yellow rectangle
rect2_width, rect2_height = 200, 70
top_left2 = (width - rect2_width - 20, height - rect2_height - 20)

bottom_right2 = (top_left2[0] + rect2_width, top_left2[1] + rect2_height)

cv2.rectangle(image_rgb, top_left2, bottom_right2, (255, 0, 255), 3)  # Magenta rectangle
center1_x = top_left1[0] + rect1_width // 2

center1_y = top_left1[1] + rect1_height // 2

cv2.circle(image_rgb, (center1_x, center1_y), 15, (0, 255, 0), -1)  # Filled green circle
center2_x = top_left2[0] + rect2_width // 2

center2_y = top_left2[1] + rect2_height // 2

cv2.circle(image_rgb, (center2_x, center2_y), 15, (0, 255, 0), -1)  # Filled green circle
cv2.line(image_rgb, (center1_x, center1_y), (center2_x, center2_y), (0, 255, 0), 3)
cv2.putText(image_rgb, 'Region 1', (top_left1[0], top_left1[1] - 10), cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 255, 255), 2, cv2.LINE_AA)
cv2.arrowedLine(image_rgb, (200,20),(200,180), (255, 255, 0), 3, tipLength=0.05)
plt.imshow(image_rgb)

plt.axis('off')

plt.show()


