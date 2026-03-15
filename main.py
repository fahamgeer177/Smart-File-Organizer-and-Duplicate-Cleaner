"""
Smart File Organizer & Duplicate Cleaner
Entry point for the application.
"""
from organizer.scanner import DirectoryScanner
from organizer.categorizer import FileCategorizer
from organizer.deduplicator import DuplicateCleaner
from organizer.organizer import FileOrganizer
from organizer.reporter import CleanupReporter
import logging
import sys


def main(target_dir):
    logging.basicConfig(filename="logs/organizer.log", level=logging.INFO,
                        format="%(asctime)s %(levelname)s:%(message)s")
    try:
        scanner = DirectoryScanner(target_dir)
        files = scanner.scan()
        categorizer = FileCategorizer()
        categorized = categorizer.categorize(files)
        deduplicator = DuplicateCleaner()
        unique_files, duplicates = deduplicator.remove_duplicates(categorized)
        organizer = FileOrganizer()
        organizer.organize(unique_files)
        reporter = CleanupReporter()
        reporter.generate_report(unique_files, duplicates)
        print("Cleanup and organization complete. See logs/organizer.log for details.")
    except Exception as e:
        logging.error(f"Error: {e}")
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <target_directory>")
    else:
        main(sys.argv[1])
