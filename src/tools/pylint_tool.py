import subprocess
import json
import os

class PylintTool:
    @staticmethod
    def analyze_file(filepath):
        """Runs pylint on a file and returns the score and messages."""
        if not os.path.exists(filepath):
            return {"error": "File not found", "score": 0.0}

        # Run pylint with JSON output for easy parsing
        # We also want the score, which isn't always in JSON, so we might run it twice or parse carefully.
        # Simple approach: standard text output for the LLM to read, maybe extract score.
        
        try:
            result = subprocess.run(
                ["pylint", filepath, "--output-format=text"],
                capture_output=True,
                text=True,
                encoding='utf-8' # Ensure encoding is handled
            )
            output = result.stdout
            
            # Extract score
            score = 0.0
            for line in output.splitlines():
                if "Your code has been rated at" in line:
                    try:
                        score_part = line.split("rated at")[1].split("/")[0].strip()
                        score = float(score_part)
                    except:
                        pass
            
            return {
                "output": output,
                "score": score
            }
        except Exception as e:
            return {"error": str(e), "score": 0.0}
