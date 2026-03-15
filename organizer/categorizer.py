from pathlib import Path
from typing import List, Dict
import mimetypes
import datetime

class FileCategorizer:
    """
    Categorizes files by type and date.
    """
    def categorize(self, files: List[Dict]) -> List[Dict]:
        for file in files:
            file['type'] = self.get_type(file['path'])
            file['date'] = self.get_date(file['path'])
        return files

    def get_type(self, path: Path) -> str:
        mime, _ = mimetypes.guess_type(str(path))
        if mime:
            if mime.startswith('image'): return 'Images'
            if mime.startswith('video'): return 'Videos'
            if mime.startswith('audio'): return 'Audio'
            if mime.startswith('application/pdf'): return 'Documents'
            if mime.startswith('text'): return 'Documents'
        return 'Others'

    def get_date(self, path: Path) -> str:
        mtime = path.stat().st_mtime
        dt = datetime.datetime.fromtimestamp(mtime)
        return dt.strftime('%Y-%m')  # e.g., 2025-07
