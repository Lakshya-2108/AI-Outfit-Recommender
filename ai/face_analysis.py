import cv2


def detect_face(image_path):
    """
    Checks whether the uploaded image contains a clear detectable face.

    Returns:
        valid  -> True or False
        face   -> coordinates of the largest detected face
        message -> result message
    """

    # Read the image
    image = cv2.imread(image_path)

    # Check if the image can be opened
    if image is None:
        return {
            "valid": False,
            "face": None,
            "message": "The image could not be processed."
        }

    # Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # OpenCV's built-in face detector
    cascade_path = (
        cv2.data.haarcascades
        + "haarcascade_frontalface_default.xml"
    )

    face_detector = cv2.CascadeClassifier(cascade_path)

    # Detect faces
    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )

    # No face found
    if len(faces) == 0:
        return {
            "valid": False,
            "face": None,
            "message": (
                "This photo does not meet the requirements. "
                "Please upload a clear photo with a visible face."
            )
        }

    # Select the largest face
    largest_face = max(
        faces,
        key=lambda face: face[2] * face[3]
    )

    return {
        "valid": True,
        "face": largest_face,
        "message": "Face detected successfully."
    }
if __name__ == "__main__":

    image_path = input("Enter the full path of a photo: ")

    result = detect_face(image_path)

    print("\nResult:")
    print(result)