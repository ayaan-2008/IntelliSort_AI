# IntelliSort AI

IntelliSort AI is an AI-powered smart file organizer that automatically scans, classifies, and organizes files into folders using Machine Learning and Python automation.

[![machine-learning](https://img.shields.io/badge/machine--learning-ML-blue)](https://github.com/topics/machine-learning)
[![python](https://img.shields.io/badge/python-3776AB?style=flat&logo=python&logoColor=white)](https://github.com/topics/python)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F8993D?style=flat&logo=scikit-learn&logoColor=white)](https://github.com/topics/scikit-learn)
[![file-organization](https://img.shields.io/badge/file--organization-Automation-orange)](https://github.com/topics/file-organization)
[![artificial-intelligence](https://img.shields.io/badge/artificial--intelligence-AI-green)](https://github.com/topics/artificial-intelligence)
[![text-classification](https://img.shields.io/badge/text--classification-NLP-purple)](https://github.com/topics/text-classification)
[![automation](https://img.shields.io/badge/automation-Script-red)](https://github.com/topics/automation)

---
Overview:

Before Running The Program:

<img width="705" height="362" alt="image" src="https://github.com/user-attachments/assets/6d68c221-2471-43a2-b961-83e61fb993d5" />

After Running The Program:

<img width="1919" height="1032" alt="image" src="https://github.com/user-attachments/assets/4975d392-216e-41c7-a011-d639f25729b2" />


<img width="708" height="136" alt="image" src="https://github.com/user-attachments/assets/9ed18501-1e67-41d0-a938-f673948eb347" />

EACH OF THE FILES HAVE BEEN SORTED BASED ON THEIR TYPE! in their respective folders.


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
