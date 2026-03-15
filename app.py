import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QTextEdit, QMessageBox
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from organizer.scanner import DirectoryScanner
from organizer.categorizer import FileCategorizer
from organizer.deduplicator import DuplicateCleaner
from organizer.organizer import FileOrganizer
from organizer.reporter import CleanupReporter


# Worker thread for running the organizer process
class OrganizerWorker(QThread):
    log_signal = pyqtSignal(str)
    done_signal = pyqtSignal()
    error_signal = pyqtSignal(str)

    def __init__(self, target_dir):
        super().__init__()
        self.target_dir = target_dir

    def run(self):
        try:
            self.log_signal.emit(f"Scanning directory: {self.target_dir}")
            scanner = DirectoryScanner(self.target_dir)
            files = scanner.scan()
            self.log_signal.emit(f"Scanned {len(files)} files.")
            categorizer = FileCategorizer()
            self.log_signal.emit("Categorizing files...")
            categorized = categorizer.categorize(files)
            deduplicator = DuplicateCleaner()
            self.log_signal.emit("Detecting and removing duplicates...")
            unique_files, duplicates = deduplicator.remove_duplicates(categorized)
            self.log_signal.emit(f"Removed {len(duplicates)} duplicates.")
            organizer = FileOrganizer()
            self.log_signal.emit("Organizing files...")
            organizer.organize(unique_files)
            reporter = CleanupReporter()
            self.log_signal.emit("Generating report...")
            reporter.generate_report(unique_files, duplicates)
            self.log_signal.emit("Cleanup and organization complete. See logs/organizer.log for details.")
            self.done_signal.emit()
        except Exception as e:
            self.error_signal.emit(str(e))


class OrganizerApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Smart File Organizer & Duplicate Cleaner')
        self.setGeometry(100, 100, 600, 400)
        self.layout = QVBoxLayout()
        self.label = QLabel('Select a directory to organize:')
        self.layout.addWidget(self.label)
        self.select_btn = QPushButton('Browse Folder')
        self.select_btn.clicked.connect(self.browse_folder)
        self.layout.addWidget(self.select_btn)
        self.run_btn = QPushButton('Organize & Clean')
        self.run_btn.clicked.connect(self.run_organizer)
        self.run_btn.setEnabled(False)
        self.layout.addWidget(self.run_btn)
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.layout.addWidget(self.log_output)
        self.setLayout(self.layout)
        self.target_dir = None
        self.worker = None

    def browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, 'Select Directory')
        if folder:
            self.target_dir = folder
            self.label.setText(f'Selected: {folder}')
            self.run_btn.setEnabled(True)

    def run_organizer(self):
        if not self.target_dir:
            QMessageBox.warning(self, 'No Directory', 'Please select a directory first.')
            return
        self.log_output.clear()
        self.run_btn.setEnabled(False)
        self.worker = OrganizerWorker(self.target_dir)
        self.worker.log_signal.connect(self.append_log)
        self.worker.done_signal.connect(self.on_done)
        self.worker.error_signal.connect(self.on_error)
        self.worker.start()

    def append_log(self, message):
        self.log_output.append(message)
        self.log_output.verticalScrollBar().setValue(self.log_output.verticalScrollBar().maximum())

    def on_done(self):
        self.run_btn.setEnabled(True)

    def on_error(self, message):
        self.append_log(f"Error: {message}")
        QMessageBox.critical(self, 'Error', message)
        self.run_btn.setEnabled(True)

def main():
    app = QApplication(sys.argv)
    window = OrganizerApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
