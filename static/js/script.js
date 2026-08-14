// =========================================
// IMAGE UPLOAD PREVIEW
// =========================================

const imageInput = document.getElementById("imageInput");
const imagePreview = document.getElementById("imagePreview");
const previewContainer = document.getElementById("previewContainer");
const fileName = document.getElementById("fileName");
const uploadForm = document.getElementById("uploadForm");
const analyzeButton = document.getElementById("analyzeButton");


// =========================================
// PHOTO PREVIEW
// =========================================

if (imageInput) {

    imageInput.addEventListener("change", function () {

        const file = this.files[0];

        if (!file) {
            return;
        }

        fileName.textContent = file.name;

        const reader = new FileReader();

        reader.onload = function (event) {

            imagePreview.src = event.target.result;

            previewContainer.classList.add("active");

        };

        reader.readAsDataURL(file);

    });

}


// =========================================
// ANALYZE BUTTON
// =========================================

if (uploadForm) {

    uploadForm.addEventListener("submit", function () {

        if (analyzeButton) {

            analyzeButton.innerHTML =
                "Analyzing your style...";

            analyzeButton.disabled = true;

        }

    });

}


// =========================================
// APPLY AI COLORS
// =========================================

const colorPreviews =
    document.querySelectorAll(".color-preview");

colorPreviews.forEach(function (preview) {

    const color =
        preview.getAttribute("data-color");

    if (color) {

        preview.style.backgroundColor = color;

    }

});


// =========================================
// AUTOMATICALLY SCROLL TO AI RESULT
// =========================================

window.addEventListener("load", function () {

    const resultSection =
        document.querySelector(".result-section");

    if (resultSection) {

        setTimeout(function () {

            resultSection.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });

        }, 300);

    }

});