import hashlib
from pathlib import Path
from typing import List, Dict, Tuple
import logging

class DuplicateCleaner:
    """
    Detects and removes duplicate files using SHA256 hashing.
    """
    def remove_duplicates(self, files: List[Dict]) -> Tuple[List[Dict], List[Dict]]:
        seen = {}
        unique = []
        duplicates = []
        for file in files:
            try:
                file_hash = self.hash_file(file['path'])
                if file_hash in seen:
                    duplicates.append(file)
                    file['path'].unlink()  # Remove duplicate
                    logging.info(f"Removed duplicate: {file['path']}")
                else:
                    seen[file_hash] = file['path']
                    unique.append(file)
            except Exception as e:
                logging.warning(f"Failed to hash {file['path']}: {e}")
        return unique, duplicates

    def hash_file(self, path: Path, chunk_size: int = 65536) -> str:
        hasher = hashlib.sha256()
        with open(path, 'rb') as f:
            for chunk in iter(lambda: f.read(chunk_size), b''):
                hasher.update(chunk)
        return hasher.hexdigest()
