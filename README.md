# Command-Line Face Anonymizer

## Overview
This is a headless, Command-Line Interface (CLI) Computer Vision tool that automatically detects and blurs faces in images to preserve privacy. It uses OpenCV's Haar Cascade classifier.

## Setup Instructions
1. Ensure Python 3.8+ is installed.
2. Open your terminal and navigate to this project's root folder.
3. Install dependencies:
   `pip install -r requirements.txt`

## How to Run (CLI Only)
To process an image, run the following command in your terminal:
`python anonymize.py --mode image --input sample_inputs/test_image.jpg --output sample_outputs/blurred_image.jpg`

The script will locate the face, apply a Gaussian blur, and save the result in the `sample_outputs` folder without opening any GUI windows.
