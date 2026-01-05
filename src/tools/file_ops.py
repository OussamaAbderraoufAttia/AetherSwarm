import os
import shutil

class FileOps:
    def __init__(self, sandbox_dir="sandbox"):
        self.sandbox_dir = os.path.abspath(sandbox_dir)
        if not os.path.exists(self.sandbox_dir):
            os.makedirs(self.sandbox_dir)

    def _is_safe_path(self, filepath):
        """Ensures the path is within the sandbox."""
        abs_path = os.path.abspath(filepath)
        return abs_path.startswith(self.sandbox_dir)

    def read_file(self, filepath):
        """Reads a file from the sandbox."""
        if not self._is_safe_path(filepath):
            raise ValueError(f"Security Violation: Cannot read outside sandbox ({filepath})")
        
        if not os.path.exists(filepath):
            return None
            
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()

    def write_file(self, filepath, content):
        """Writes content to a file in the sandbox."""
        if not self._is_safe_path(filepath):
            raise ValueError(f"Security Violation: Cannot write outside sandbox ({filepath})")
        
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully wrote to {filepath}"

    def list_files(self, recursive=True):
        """Lists all files in the sandbox."""
        files = []
        for root, _, filenames in os.walk(self.sandbox_dir):
            for filename in filenames:
                files.append(os.path.join(root, filename))
        return files
