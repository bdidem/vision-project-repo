import os
import cv2

def load_images(folder):
    images = []
    for file in os.listdir(folder):
        img = cv2.imread(os.path.join(folder, file))
        if img is not None:
            images.append(img)
    return images

print("Data loader ready")
