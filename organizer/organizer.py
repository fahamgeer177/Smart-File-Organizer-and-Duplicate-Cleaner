import shutil
from pathlib import Path
from typing import List, Dict
import logging

class FileOrganizer:
    """
    Organizes files into structured folders by type and date.
    """
    def organize(self, files: List[Dict]):
        for file in files:
            dest_dir = Path(file['path'].parent) / f"organized/{file['type']}/{file['date']}"
            dest_dir.mkdir(parents=True, exist_ok=True)
            dest_path = dest_dir / file['path'].name
            try:
                shutil.move(str(file['path']), str(dest_path))
                logging.info(f"Moved {file['path']} to {dest_path}")
            except Exception as e:
                logging.warning(f"Failed to move {file['path']}: {e}")
