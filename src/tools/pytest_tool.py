import subprocess
import os

class PytestTool:
    @staticmethod
    def run_tests(test_dir="sandbox"):
        """Runs pytest on the directory and returns results."""
        try:
            # We run pytest and capture output.
            # Using --maxfail=5 to stop early if it's a total disaster.
            result = subprocess.run(
                ["pytest", test_dir, "--maxfail=5", "-v"],
                capture_output=True,
                text=True,
                encoding='utf-8'
            )
            
            success = (result.returncode == 0)
            
            return {
                "success": success,
                "output": result.stdout + "\n" + result.stderr,
                "return_code": result.returncode
            }
        except Exception as e:
            return {
                "success": False,
                "output": f"Execution Error: {str(e)}",
                "return_code": -1
            }
