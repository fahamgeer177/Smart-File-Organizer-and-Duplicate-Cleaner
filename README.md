# Smart File Organizer & Duplicate Cleaner

> Organize messy folders, remove duplicate files, and generate cleanup reports with a Python CLI and PyQt5 desktop GUI.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-1f6feb?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Portfolio%20Ready-2ea44f?style=for-the-badge)

## ✨ Overview

Smart File Organizer & Duplicate Cleaner is a modular Python project that scans a directory, categorizes files by type and modified date, removes duplicates using SHA256 hashing, and reorganizes the remaining files into a cleaner structure.

It supports both:

- 🖥️ A command-line workflow for quick execution
- 🎛️ A PyQt5 graphical interface for interactive use

## 🚀 Features

- 📁 Recursively scans directories and collects file metadata
- 🧠 Categorizes files into groups such as Images, Videos, Audio, Documents, and Others
- 🔐 Detects duplicates with SHA256 hashing
- 🧹 Removes duplicate files automatically
- 🗂️ Reorganizes files into structured folders by file type and month
- 📝 Generates logs and a cleanup report after each run
- 🧩 Uses a modular OOP-based architecture that is easy to extend

## 🛠️ Tech Stack

- Python
- PyQt5
- Standard library modules: pathlib, hashlib, mimetypes, logging, shutil

## 📦 Installation

```bash
pip install -r requirements.txt
```

## ▶️ How To Run

### CLI Mode

```bash
python main.py <target_directory>
```

Example:

```bash
python main.py C:\Users\YourName\Downloads
```

### GUI Mode

```bash
python app.py
```

From the GUI:

- Select a folder
- Click `Organize & Clean`
- Watch progress updates in the live log panel

## 🧭 What The Tool Does

Given a target folder, the app will:

1. Scan every file recursively
2. Categorize each file by type and modified month
3. Remove duplicates based on file content hash
4. Move remaining files into an `organized/` folder structure
5. Write logs and a cleanup report into `logs/`

Example output layout:

```text
target-folder/
├── organized/
│   ├── Documents/
│   │   └── 2026-03/
│   ├── Images/
│   │   └── 2026-03/
│   └── Others/
└── original files cleaned up
```

## 📁 Project Structure

```text
.
├── app.py
├── main.py
├── requirements.txt
├── logs/
└── organizer/
    ├── __init__.py
    ├── categorizer.py
    ├── deduplicator.py
    ├── organizer.py
    ├── reporter.py
    ├── scanner.py
    └── utils.py
```

## ⚠️ Important Note

This project removes duplicate files automatically. Test it on a sample folder before using it on important personal or work data.

## 🌱 Possible Improvements

- Add a preview mode before deleting duplicates
- Add unit tests for each core module
- Support more file categories and custom rules
- Add export options for JSON or CSV reports

## 📌 Why This Project Stands Out

- Clean separation of concerns across modules
- Practical combination of CLI and desktop GUI
- Real filesystem automation with hashing and reporting
- Strong portfolio value for Python, OOP, and desktop app development

---

Built as a practical automation portfolio project.
