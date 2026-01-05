import json
from langchain_core.prompts import ChatPromptTemplate
from src.agents.base_agent import BaseAgent, ActionType
from src.tools.pylint_tool import PylintTool
from src.tools.file_ops import FileOps

class AuditorAgent(BaseAgent):
    def __init__(self):
        super().__init__(agent_name="Auditor", temperature=0.2)
        self.file_ops = FileOps()

    def analyze(self, file_path):
        """Analyzes the code and produces a refactoring plan."""
        code = self.file_ops.read_file(file_path)
        if not code:
            return {"error": "File not found"}

        # 1. Static Analysis
        pylint_result = PylintTool.analyze_file(file_path)
        
        # 2. Prompt Engineering
        prompt_template = ChatPromptTemplate.from_template(
            """You are a Senior Python Software Engineer performing a code audit.
            
            GOAL: Create a refactoring plan to fix bugs, improve code quality, and ensure the code is robust.
            
            CONTEXT:
            File: {file_path}
            Pylint Score: {score}/10.0
            Pylint Messages:
            {pylint_output}
            
            SOURCE CODE:
            ```python
            {code}
            ```
            
            INSTRUCTIONS:
            1. Analyze the Pylint errors. Ignore purely cosmetic specificities if the logic is broken.
            2. Look for logical bugs, missing error handling, and security risks.
            3. Look for missing docstrings or type hints.
            4. Output a JSON object with the following structure:
            {{
                "critical_issues": ["list of critical bugs"],
                "improvements": ["list of quality improvements"],
                "plan": [
                    {{
                        "action": "description of specific change",
                        "target_lines": "approximate line numbers",
                        "rationale": "why this change is needed"
                    }}
                ]
            }}
            
            RETURN ONLY VALID JSON.
            """
        )
        
        prompt = prompt_template.format_messages(
            file_path=file_path,
            score=pylint_result.get("score", 0),
            pylint_output=pylint_result.get("output", "No output"),
            code=code
        )
        
        # 3. LLM Call
        response = self.llm.invoke(prompt)
        content = response.content
        
        # 4. Clean JSON (Basic cleanup for markdown code blocks)
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        # 5. Logging
        self.log(
            action=ActionType.ANALYSIS,
            details={
                "file_analyzed": file_path,
                "input_prompt": prompt[0].content,
                "output_response": response.content,
                "pylint_score": pylint_result.get("score")
            }
        )
        
        try:
            return json.loads(content)
        except json.JSONDecodeError:
             # Fallback if JSON fails, return raw plan
            return {"error": "Failed to parse JSON", "raw_response": content}
