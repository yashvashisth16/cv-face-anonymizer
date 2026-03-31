import cv2
import argparse
import os
import sys

def blur_face(image, face_bbox):
    """Applies a Gaussian blur to the detected face region."""
    x, y, w, h = face_bbox
    
    # Extract the face region
    face_roi = image[y:y+h, x:x+w]
    if face_roi.size == 0:
        return image
        
    # Apply heavy blur
    blur_amount = 75
    blurred_roi = cv2.GaussianBlur(face_roi, (blur_amount, blur_amount), 30)
    image[y:y+h, x:x+w] = blurred_roi
    return image

def process_media(input_path, output_path, mode):
    """Processes an image from the command line."""
    if not os.path.exists(input_path):
        print(f"Error: Input file {input_path} not found.")
        sys.exit(1)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Use OpenCV's built-in face detector (NO Mediapipe needed!)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    if mode == "image":
        print(f"Processing image: {input_path}...")
        image = cv2.imread(input_path)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        
        if len(faces) > 0:
            for (x, y, w, h) in faces:
                image = blur_face(image, [x, y, w, h])
            print(f"Found and blurred {len(faces)} face(s).")
        else:
            print("No faces detected.")
            
        cv2.imwrite(output_path, image)
        print(f"Saved successfully to: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CLI Face Anonymizer")
    parser.add_argument("--mode", choices=["image"], required=True, help="Processing mode: 'image'")
    parser.add_argument("--input", required=True, help="Path to input file")
    parser.add_argument("--output", required=True, help="Path to save output")
    
    args = parser.parse_args()
    process_media(args.input, args.output, args.mode)