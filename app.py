from flask import Flask, render_template, request, redirect, send_from_directory
from db import db, cursor
import os

app = Flask(__name__)

# -----------------------------
# Upload Folder
# -----------------------------
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

VIDEO_FOLDER = "videos"
app.config["VIDEO_FOLDER"] = VIDEO_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

if not os.path.exists(VIDEO_FOLDER):
    os.makedirs(VIDEO_FOLDER)

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# -----------------------------
# Home
# -----------------------------
@app.route("/")
def home():
    return redirect("/student")


# -----------------------------
# Student Registration Page
# -----------------------------
@app.route("/student")
def student():
    return render_template("student.html")


# -----------------------------
# Save Student
# -----------------------------
@app.route("/add_student", methods=["POST"])
def add_student():

    name = request.form["name"]
    reg_no = request.form["reg_no"]
    department = request.form["department"]
    year = request.form["year"]
    section = request.form["section"]

    photo = request.files["photo"]

    filename = photo.filename

    photo.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    sql = """
    INSERT INTO students
    (name, reg_no, department, year, section, photo)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        name,
        reg_no,
        department,
        year,
        section,
        filename
    )

    cursor.execute(sql, values)
    db.commit()

    return redirect("/students")


# -----------------------------
# View Students
# -----------------------------
@app.route("/students")
def students():

    cursor.execute("SELECT * FROM students")

    data = cursor.fetchall()

    return render_template("students.html", students=data)


# -----------------------------
# Edit Student
# -----------------------------
@app.route("/edit_student/<int:id>")
def edit_student(id):

    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))

    student = cursor.fetchone()

    return render_template("edit_student.html", student=student)


# -----------------------------
# Update Student
# -----------------------------
@app.route("/update_student/<int:id>", methods=["POST"])
def update_student(id):

    name = request.form["name"]
    reg_no = request.form["reg_no"]
    department = request.form["department"]
    year = request.form["year"]
    section = request.form["section"]

    sql = """
    UPDATE students
    SET
        name=%s,
        reg_no=%s,
        department=%s,
        year=%s,
        section=%s
    WHERE id=%s
    """

    values = (
        name,
        reg_no,
        department,
        year,
        section,
        id
    )

    cursor.execute(sql, values)
    db.commit()

    return redirect("/students")


# -----------------------------
# Delete Student
# -----------------------------
@app.route("/delete_student/<int:id>")
def delete_student(id):

    # Get photo name
    cursor.execute("SELECT photo FROM students WHERE id=%s", (id,))
    photo = cursor.fetchone()

    if photo:
        image_path = os.path.join(app.config["UPLOAD_FOLDER"], photo[0])

        if os.path.exists(image_path):
            os.remove(image_path)

    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()

    return redirect("/students")



# -----------------------------
# Upload Video Page
# -----------------------------
@app.route("/upload_video")
def upload_video():
    return render_template("upload_video.html")


# -----------------------------
# Save Video
# -----------------------------
@app.route("/save_video", methods=["POST"])
def save_video():

    department = request.form["department"]
    year = request.form["year"]
    section = request.form["section"]
    subject = request.form["subject"]

    video = request.files["video"]

    filename = video.filename

    video.save(os.path.join(app.config["VIDEO_FOLDER"], filename))

    sql = """
    INSERT INTO videos
    (department, year, section, subject, video_name)
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (
        department,
        year,
        section,
        subject,
        filename
    )

    cursor.execute(sql, values)
    db.commit()

    return redirect("/upload_video")


# -----------------------------
# Show Uploaded Images
# -----------------------------
@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

VIDEO_FOLDER = "videos"
app.config["VIDEO_FOLDER"] = VIDEO_FOLDER

if not os.path.exists(VIDEO_FOLDER):
    os.makedirs(VIDEO_FOLDER)

if not os.path.exists(VIDEO_FOLDER):
    os.makedirs(VIDEO_FOLDER)

@app.route("/videos")
def videos():

    cursor.execute("SELECT * FROM videos")

    data = cursor.fetchall()

    return render_template("videos.html", videos=data)
# -----------------------------
# Run Application
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)