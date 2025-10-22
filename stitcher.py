import cv2
import numpy as np
import argparse
import sys
import os

def process_video_with_stitcher(video_path, output_path, scale=0.4, skip=5):
    """
    Reads a video file, extracts frames, and stitches them into a panorama.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video file {video_path}")
        sys.exit(1) # <-- Force exit on error

    frames = []
    count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if count % skip == 0:
            try:
                frame = cv2.resize(frame, (0, 0), fx=scale, fy=scale)
                frames.append(frame)
            except cv2.error as e:
                print(f"Error resizing frame: {e}")
                continue 

        count += 1

    cap.release()

    if not frames:
        print("Error: No frames were extracted from the video.")
        sys.exit(1) # <-- Force exit on error

    print(f"📸 Total frames extracted for stitching: {len(frames)}")

    # Create a stitcher object
    stitcher = cv2.Stitcher_create()
    print("... stitching frames. This can take a moment ...")
    status, pano = stitcher.stitch(frames)

    if status == cv2.Stitcher_OK:
        print("✅ Panorama created successfully!")
        
        output_dir = os.path.dirname(output_path)
        
        if output_dir and not os.path.exists(output_dir):
            print(f"🛠️ Creating output directory: {output_dir}")
            os.makedirs(output_dir)
            
        cv2.imwrite(output_path, pano)
        print(f"💾 Panorama saved to {output_path}")
        
    else:
        # --- THIS IS ALMOST CERTAINLY WHAT'S HAPPENING ---
        print("---")
        print(f"❌ STITCHING FAILED. (Error code: {status})")
        print("This is the most common issue. The stitcher couldn't find a match between your frames.")
        print("Try these solutions:")
        print("  1. Use a video that pans slower and smoother.")
        print("  2. Try skipping FEWER frames (e.g., add `-k 2` to your command).")
        print("  3. Try skipping MORE frames (e.g., add `-k 10` to your command).")
        print("---")
        sys.exit(1) # <-- FORCE SCRIPT TO EXIT WITH AN ERROR

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create a panorama from a video file.")

    parser.add_argument("-i", "--input", 
                        required=True, 
                        help="Path to the input video file.")

    parser.add_argument("-o", "--output", 
                        default="panorama_stitched.jpg", 
                        help="Path to save the output panorama image. (default: panorama_stitched.jpg)")

    parser.add_argument("-s", "--scale", 
                        type=float, 
                        default=0.4, 
                        help="Scale factor to resize frames (e.g., 0.4 = 40%%). (default: 0.4)")

    parser.add_argument("-k", "--skip", 
                        type=int, 
                        default=5, 
                        help="Use every Nth frame for stitching. (default: 5)")

    args = parser.parse_args()
    process_video_with_stitcher(args.input, args.output, args.scale, args.skip)