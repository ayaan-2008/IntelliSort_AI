# IntelliSort AI 🧠📂

IntelliSort AI is an AI-powered smart file organizer that automatically scans, classifies, and organizes files into folders using Machine Learning and Python automation.

---

# Features

- Automatic file organization
- AI-based file classification
- File extension detection
- Dynamic folder creation
- Smart desktop cleanup
- Hybrid AI + rule-based system

---

# Technologies Used

- Python
- Scikit-learn
- OS Automation
- Machine Learning
- Naive Bayes Classification

---

# Libraries Used

## Built-in Libraries
- os
- shutil

## External Libraries
- scikit-learn

---

# Installation

## 1. Clone Repository

'''bash
git clone https://github.com/ayaan-2008/IntelliSortAI.git'''

2. Open Project Folder
cd IntelliSortAI
3. Install Required Library
pip install scikit-learn
Project Structure
IntelliSortAI/
│
├── sort.py
├── README.md
└── test_folder/
How It Works

The system works in 4 stages:

Scans files from target folder
Uses Machine Learning to predict file categories
Verifies file type using extensions
Automatically creates folders and moves files
Machine Learning Used

The project uses:

CountVectorizer
Multinomial Naive Bayes

The AI model learns filename patterns and predicts categories such as:

Images
Audio
Videos
Documents
Code
Archives
Software
Run The Project

Place random files inside:

test_folder/

Then run:

python main.py
Example Output
FILE: song.mp3
CATEGORY: Audio
MOVED TO: test_folder/Audio
Example Categories
Images
Documents
Audio
Videos
Code
Archives
Software
Future Improvements
GUI Interface
Drag-and-drop support
Duplicate file detection
Automatic file renaming
Deep Learning integration


Author
AYAAN
Developed as an AI + Automation project using Python and Machine Learning.
