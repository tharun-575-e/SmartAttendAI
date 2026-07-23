import cv2
import os

VIDEO_PATH = "videos/classroom.mp4"
OUTPUT_FOLDER = "extracted_frames"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print("❌ Video not found!")
    exit()

frame_count = 0
saved = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    # Save every 30th frame
    if frame_count % 30 == 0:

        filename = os.path.join(
            OUTPUT_FOLDER,
            f"frame_{saved:04d}.jpg"
        )

        cv2.imwrite(filename, frame)

        print(f"Saved : {filename}")

        saved += 1

    frame_count += 1

cap.release()

print("\n✅ Frame Extraction Completed")
print(f"Frames Saved : {saved}")