import cv2
import os
import shutil

input_folder = "raw_frames"
output_folder = "clean_data"

os.makedirs(output_folder, exist_ok=True)

def is_blurry(image, threshold=100):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    variance = cv2.Laplacian(gray, cv2.CV_64F).var()
    return variance < threshold

count = 0

for file in os.listdir(input_folder):
    path = os.path.join(input_folder, file)
    img = cv2.imread(path)

    if img is None:
        continue

    if not is_blurry(img):
        shutil.copy(path, os.path.join(output_folder, file))
        count += 1

print("Clean images saved:", count)