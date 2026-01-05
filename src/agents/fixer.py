from langchain_core.prompts import ChatPromptTemplate
from src.agents.base_agent import BaseAgent, ActionType
from src.tools.file_ops import FileOps

class FixerAgent(BaseAgent):
    def __init__(self):
        super().__init__(agent_name="Fixer", temperature=0.2)
        self.file_ops = FileOps()

    def fix(self, file_path, plan, execution_errors=None):
        """Applies fixes to the code based on the plan or errors."""
        code = self.file_ops.read_file(file_path)
        if not code:
            return {"error": "File not found"}

        # Construct Context
        context = f"Refactoring Plan:\n{plan}"
        if execution_errors:
            context += f"\n\nPrevious Execution/Test Errors:\n{execution_errors}"

        # Prompt
        prompt_template = ChatPromptTemplate.from_template(
            """You are a Python Expert (The Fixer).
            
            GOAL: Rewrite the provided Python code to address issues identified in the Refactoring Plan or Execution Errors.
            
            CONTEXT:
            File: {file_path}
            
            INSTRUCTIONS:
            {context}
            
            SOURCE CODE:
            ```python
            {code}
            ```
            
            REQUIREMENTS:
            1. Return the FULLY CORRECTED file content.
            2. Do NOT leave TODOs or placeholders.
            3. Ensure all imports are correct.
            4. Fix pylint issues and logic bugs.
            
            OUTPUT FORMAT:
            Return ONLY the valid Python code inside markdown code blocks, e.g.:
            ```python
            # corrected code...
            ```
            """
        )
        
        prompt = prompt_template.format_messages(
            file_path=file_path,
            context=context,
            code=code
        )
        
        # LLM Call
        response = self.llm.invoke(prompt)
        content = response.content
        
        # Extract Code
        new_code = content
        if "```python" in content:
            new_code = content.split("```python")[1].split("```")[0].strip()
        elif "```" in content:
             new_code = content.split("```")[1].split("```")[0].strip()
             
        # Write to file
        self.file_ops.write_file(file_path, new_code)
        
        # Logging
        self.log(
            action=ActionType.FIX,
            details={
                "file_analyzed": file_path,
                "input_prompt": prompt[0].content,
                "output_response": response.content,
                "applied_fixes_summary": "Applied fixes based on plan/errors."
            }
        )
        
        return {"status": "Fixed", "file": file_path}
