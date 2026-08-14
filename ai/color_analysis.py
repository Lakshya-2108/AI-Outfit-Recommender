import cv2
import numpy as np


def analyze_colors(image_path, face):

    image = cv2.imread(image_path)

    if image is None:
        return {
            "skin_tone": "Unknown",
            "skin_rgb": (0, 0, 0),
            "hair_color": "Unknown",
            "hair_rgb": (0, 0, 0)
        }

    x, y, w, h = face

    height, width = image.shape[:2]

    x1 = max(0, x)
    y1 = max(0, y)
    x2 = min(width, x + w)
    y2 = min(height, y + h)

    face_crop = image[y1:y2, x1:x2]

    if face_crop.size == 0:
        return {
            "skin_tone": "Unknown",
            "skin_rgb": (0, 0, 0),
            "hair_color": "Unknown",
            "hair_rgb": (0, 0, 0)
        }

    face_h, face_w = face_crop.shape[:2]

    # ==========================================
    # SKIN ANALYSIS
    # ==========================================

    # Focus on central face area
    skin_region = face_crop[
        int(face_h * 0.30):int(face_h * 0.75),
        int(face_w * 0.20):int(face_w * 0.80)
    ]

    hsv = cv2.cvtColor(
        skin_region,
        cv2.COLOR_BGR2HSV
    )

    rgb = cv2.cvtColor(
        skin_region,
        cv2.COLOR_BGR2RGB
    )

    # Skin-color range
    lower_skin = np.array([0, 25, 40])
    upper_skin = np.array([35, 255, 255])

    mask = cv2.inRange(
        hsv,
        lower_skin,
        upper_skin
    )

    skin_pixels = rgb[mask > 0]

    if len(skin_pixels) < 50:

        # If insufficient skin pixels,
        # use the central region as fallback.
        skin_pixels = rgb.reshape(-1, 3)

    # Remove extreme lighting pixels
    brightness = np.mean(
        skin_pixels,
        axis=1
    )

    valid_pixels = skin_pixels[
        (brightness > 35) &
        (brightness < 245)
    ]

    if len(valid_pixels) > 20:
        skin_pixels = valid_pixels

    # Median is more robust than average
    skin_rgb = np.median(
        skin_pixels,
        axis=0
    )

    r, g, b = skin_rgb

    skin_brightness = (
        0.299 * r +
        0.587 * g +
        0.114 * b
    )

    # Skin tone classification
    if skin_brightness >= 205:
        skin_tone = "Very Light"

    elif skin_brightness >= 175:
        skin_tone = "Light"

    elif skin_brightness >= 145:
        skin_tone = "Medium"

    elif skin_brightness >= 115:
        skin_tone = "Tan"

    else:
        skin_tone = "Deep"


    # ==========================================
    # HAIR ANALYSIS
    # ==========================================

    # Hair is normally located ABOVE the face.
    # Expand slightly above the detected face.

    top_y = max(
        0,
        y - int(h * 0.35)
    )

    hair_x1 = max(
        0,
        x + int(w * 0.10)
    )

    hair_x2 = min(
        width,
        x + int(w * 0.90)
    )

    hair_region = image[
        top_y:y + int(h * 0.15),
        hair_x1:hair_x2
    ]

    if hair_region.size == 0:

        hair_color = "Unknown"
        hair_rgb = (0, 0, 0)

    else:

        hair_rgb_image = cv2.cvtColor(
            hair_region,
            cv2.COLOR_BGR2RGB
        )

        hair_hsv = cv2.cvtColor(
            hair_region,
            cv2.COLOR_BGR2HSV
        )

        # Hair is generally darker than bright background.
        # We use a dark-pixel mask.
        dark_mask = cv2.inRange(
            hair_hsv,
            np.array([0, 0, 0]),
            np.array([180, 255, 130])
        )

        hair_pixels = hair_rgb_image[
            dark_mask > 0
        ]

        if len(hair_pixels) < 30:

            hair_pixels = hair_rgb_image.reshape(
                -1,
                3
            )

        hair_rgb = np.median(
            hair_pixels,
            axis=0
        )

        hr, hg, hb = hair_rgb

        hair_brightness = (
            0.299 * hr +
            0.587 * hg +
            0.114 * hb
        )

        # Hair classification
        if hair_brightness < 45:

            hair_color = "Black"

        elif hair_brightness < 80:

            hair_color = "Dark Brown"

        elif hair_brightness < 125:

            hair_color = "Brown"

        elif hair_brightness < 170:

            hair_color = "Light Brown"

        else:

            hair_color = "Light"


    return {
        "skin_tone": skin_tone,

        "skin_rgb": (
            int(r),
            int(g),
            int(b)
        ),

        "hair_color": hair_color,

        "hair_rgb": (
            int(hair_rgb[0]),
            int(hair_rgb[1]),
            int(hair_rgb[2])
        )
    }
if __name__ == "__main__":

    image_path = input("Enter the full path of a photo: ")

    # Read image
    image = cv2.imread(image_path)

    if image is None:
        print("Could not open the image.")
        exit()

    # Detect face
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    cascade_path = (
        cv2.data.haarcascades
        + "haarcascade_frontalface_default.xml"
    )

    detector = cv2.CascadeClassifier(cascade_path)

    faces = detector.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )

    if len(faces) == 0:

        print("No face detected.")

    else:

        # Select largest face
        face = max(
            faces,
            key=lambda f: f[2] * f[3]
        )

        result = analyze_colors(
            image_path,
            face
        )

        print("\nColor Analysis Result:")
        print(result)