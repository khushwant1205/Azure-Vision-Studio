import requests
import json

def detect_objects_in_image(image_path, subscription_key, endpoint):
    """
    Detect objects in an image using Azure Computer Vision.

    :param image_path: Path to the image file
    :param subscription_key: Azure subscription key
    :param endpoint: Azure Computer Vision endpoint URL
    """
    object_detection_url = f"{endpoint}/vision/v3.2/detect"

    # Read the image file
    with open(image_path, 'rb') as image_file:
        image_data = image_file.read()

    # Set headers for the request
    headers = {
        'Ocp-Apim-Subscription-Key': subscription_key,
        'Content-Type': 'application/octet-stream'
    }

    # Make the request to Azure Computer Vision
    response = requests.post(object_detection_url, headers=headers, data=image_data)

    # Raise an error if the request fails
    response.raise_for_status()

    # Parse the JSON response
    analysis = response.json()

    # Display detected objects
    print("Detected objects:")
    for obj in analysis.get("objects", []):
        print(f"- {obj['object']} (confidence: {obj['confidence']:.2f})")

    return analysis

# Replace with your Azure subscription key and endpoint
SUBSCRIPTION_KEY = "Keep your API KEY"
ENDPOINT = "YOUR_AZURE_ENDPOINT"

# Replace with your image path
IMAGE_PATH = "/Users/sanjitteja/Desktop/CloudComputing/lion.jpeg"

# Perform object detection
try:
    result = detect_objects_in_image(IMAGE_PATH, SUBSCRIPTION_KEY, ENDPOINT)
    # Optionally save or further process the result
    with open("detected_objects.json", "w") as json_file:
        json.dump(result, json_file, indent=4)
    print("Detection results saved to 'detected_objects.json'")
except Exception as e:
    print(f"Error: {e}")
