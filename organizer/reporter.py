import logging
from typing import List, Dict

class CleanupReporter:
    """
    Generates cleanup reports and logs.
    """
    def generate_report(self, unique_files: List[Dict], duplicates: List[Dict]):
        report_path = "logs/cleanup_report.txt"
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("Smart File Organizer & Duplicate Cleaner Report\n")
            f.write("="*50 + "\n")
            f.write(f"Unique files organized: {len(unique_files)}\n")
            f.write(f"Duplicates removed: {len(duplicates)}\n\n")
            f.write("Duplicates:\n")
            for dup in duplicates:
                f.write(f"- {dup['path']}\n")
        logging.info(f"Cleanup report generated at {report_path}")
