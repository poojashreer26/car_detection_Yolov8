import cv2
import os

# Step 1: Define paths
video_folder = "raw_videos"
output_folder = "raw_frames"

# Step 2: Create output folder if not exists
os.makedirs(output_folder, exist_ok=True)

frame_skip = 10   # Save every 10th frame

saved_count = 0

# Step 3: Loop through videos
for video_file in os.listdir(video_folder):
    video_path = os.path.join(video_folder, video_file)

    print(f"Processing: {video_file}")

    cap = cv2.VideoCapture(video_path)
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Step 4: Save selected frames
        if frame_count % frame_skip == 0:
            filename = f"frame_{saved_count}.jpg"
            save_path = os.path.join(output_folder, filename)
            cv2.imwrite(save_path, frame)
            saved_count += 1

        frame_count += 1

    cap.release()

# Step 5: Done
print(f"✅ Total frames saved: {saved_count}")