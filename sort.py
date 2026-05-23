import os
import shutil
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# =========================
# TRAINING DATA
# =========================

training_files = [
    "resume.pdf",
    "song.mp3",
    "movie.mp4",
    "photo.png",
    "document.docx",
    "presentation.pptx",
    "setup.exe",
    "archive.zip",
    "python_code.py",
    "spreadsheet.xlsx",
]

training_labels = [
    "Documents",
    "Audio",
    "Videos",
    "Images",
    "Documents",
    "Documents",
    "Software",
    "Archives",
    "Code",
    "Documents",
]

# =========================
# AI MODEL
# =========================

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(training_files)

model = MultinomialNB()
model.fit(X, training_labels)

# =========================
# TARGET FOLDER
# =========================

target_folder = "test_folder"

if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# =========================
# FILE TYPE RULES
# =========================

file_types = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Audio": [".mp3", ".wav"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Code": [".py", ".cpp", ".c", ".java"],
    "Archives": [".zip", ".rar"],
    "Software": [".exe", ".msi"]
}

# =========================
# ORGANIZE FILES
# =========================

files = os.listdir(target_folder)

for file in files:

    file_path = os.path.join(target_folder, file)

    if os.path.isfile(file_path):

        _, extension = os.path.splitext(file)

        extension = extension.lower()

        prediction = "Others"

        # AI Prediction
        try:
            prediction = model.predict(
                vectorizer.transform([file])
            )[0]
        except:
            pass

        # Extension-based correction
        for category, extensions in file_types.items():

            if extension in extensions:
                prediction = category
                break

        # Create category folder
        category_folder = os.path.join(
            target_folder,
            prediction
        )

        if not os.path.exists(category_folder):
            os.makedirs(category_folder)

        # Move file
        new_path = os.path.join(
            category_folder,
            file
        )

        shutil.move(file_path, new_path)

        print(f"""
FILE: {file}
CATEGORY: {prediction}
MOVED TO: {category_folder}
----------------------------
""")

print("Organization Complete!")