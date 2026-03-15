import os
from pathlib import Path
from typing import List, Dict
import logging

class DirectoryScanner:
    """
    Scans directories recursively and collects file metadata.
    """
    def __init__(self, root_dir: str):
        self.root_dir = Path(root_dir)

    def scan(self) -> List[Dict]:
        files = []
        for dirpath, _, filenames in os.walk(self.root_dir):
            for filename in filenames:
                file_path = Path(dirpath) / filename
                try:
                    stat = file_path.stat()
                    files.append({
                        'path': file_path,
                        'size': stat.st_size,
                        'mtime': stat.st_mtime
                    })
                except Exception as e:
                    logging.warning(f"Failed to access {file_path}: {e}")
        return files
