
import os

FRAME_FOLDER = "frames"

print("\nDRONE IMAGE VERIFICATION\n")

for filename in sorted(os.listdir(FRAME_FOLDER)):
    if filename.lower().endswith((".jpg", ".jpeg", ".png")):
        image_path = os.path.join(FRAME_FOLDER, filename)
        print("Image found:", image_path)

print("\nImage verification completed!")
