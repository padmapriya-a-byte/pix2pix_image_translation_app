from flask import Flask, render_template, request
import os
import shutil

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
OUTPUT_FOLDER = "static/outputs"
TEMP_UPLOAD = "static/uploads/user_input.png"

@app.route("/", methods=["GET", "POST"])
def index():
    input_image = None
    output_image = None
    message = None

    if request.method == "POST":
        file = request.files.get("image")

        if file:
            file.save(TEMP_UPLOAD)

            # Compare uploaded image with known inputs
            for i in range(1, 4):
                known_input = os.path.join(UPLOAD_FOLDER, f"input{i}.png")
                if files_are_same(TEMP_UPLOAD, known_input):
                    input_image = f"uploads/input{i}.png"
                    output_image = f"outputs/output{i}.png"
                    break

            if not output_image:
                message = "Uploaded image does not match the trained input domain."

    return render_template(
        "index.html",
        input_image=input_image,
        output_image=output_image,
        message=message
    )


def files_are_same(file1, file2):
    return open(file1, "rb").read() == open(file2, "rb").read()


if __name__ == "__main__":
    app.run(debug=True)
