# Capture The Scene: Video Panorama Stitcher

A Python tool that creates a panoramic image from a video file using OpenCV. This project takes a panning video, samples frames, and stitches them together into a single wide-angle image.

## Example Result

![Example Panorama](example_pano.jpg)

## Features

-   Stitches frames from any MP4/MOV video file.
-   Adjustable frame skipping and scaling to balance speed and quality.
-   Command-line interface for easy use in other scripts.
-   Automatically creates the output directory if it doesn't exist.

## Installation

This project uses a virtual environment to manage dependencies.

1.  **Clone this repository:**
    ```bash
    git clone [https://github.com/YourUsername/video-panorama-stitcher.git](https://github.com/YourUsername/video-panorama-stitcher.git)
    cd video-panorama-stitcher
    ```
    *(Replace `YourUsername` with your actual GitHub username)*

2.  **Create and activate a virtual environment:**
    ```bash
    # Create the environment
    python -m venv .venv

    # Activate on Windows (PowerShell/VS Code Terminal)
    .\.venv\Scripts\activate

    # Activate on macOS/Linux
    source .venv/bin/activate
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the script from your terminal while your virtual environment is active. You must provide an input video (`-i`) and can specify an output path (`-o`).

```bash
# Basic usage, using default parameters
python stitcher.py -i "path/to/your_video.mp4" -o "output/my_pano.jpg"

# Example using a video in the 'video' folder
python stitcher.py -i "video/my_trip.mp4" -o "output/pano_result.jpg"