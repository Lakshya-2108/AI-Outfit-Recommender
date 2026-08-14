from flask import Flask, render_template, request
import os
import uuid

from ai.face_analysis import detect_face
from ai.color_analysis import analyze_colors
from ai.recommendation import generate_outfit


app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    image_name = None
    error = None

    if request.method == "POST":

        # -----------------------------------------
        # 1. Check uploaded file
        # -----------------------------------------

        file = request.files.get("image")

        if file is None or file.filename == "":

            error = (
                "Please select a photo before "
                "starting the analysis."
            )

            return render_template(
                "index.html",
                result=None,
                image_name=None,
                error=error
            )


        # -----------------------------------------
        # 2. Check file type
        # -----------------------------------------

        allowed_extensions = {
            ".jpg",
            ".jpeg",
            ".png",
            ".webp"
        }

        extension = os.path.splitext(
            file.filename
        )[1].lower()

        if extension not in allowed_extensions:

            error = (
                "Unsupported image format. "
                "Please upload JPG, JPEG, PNG or WEBP."
            )

            return render_template(
                "index.html",
                result=None,
                image_name=None,
                error=error
            )


        # -----------------------------------------
        # 3. Save image
        # -----------------------------------------

        image_name = (
            str(uuid.uuid4())
            + extension
        )

        image_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            image_name
        )

        file.save(image_path)


        # -----------------------------------------
        # 4. Detect face
        # -----------------------------------------

        face_result = detect_face(
            image_path
        )


        # -----------------------------------------
        # 5. Reject photo if no face
        # -----------------------------------------

        if not face_result["valid"]:

            error = face_result["message"]

            return render_template(
                "index.html",
                result=None,
                image_name=image_name,
                error=error
            )


        # -----------------------------------------
        # 6. Analyze skin tone + hair
        # -----------------------------------------

        color_result = analyze_colors(
            image_path,
            face_result["face"]
        )


        # -----------------------------------------
        # 7. Generate outfit
        # -----------------------------------------

        result = generate_outfit(
            color_result["skin_tone"],
            color_result["hair_color"]
        )


        # Add analysis information
        result["skin_tone"] = (
            color_result["skin_tone"]
        )

        result["hair_color"] = (
            color_result["hair_color"]
        )

        result["message"] = (
            "Your outfit was generated "
            "from your analyzed characteristics."
        )


    return render_template(
        "index.html",
        result=result,
        image_name=image_name,
        error=error
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )