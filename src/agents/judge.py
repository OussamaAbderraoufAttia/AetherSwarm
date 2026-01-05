from src.agents.base_agent import BaseAgent, ActionType
from src.tools.pytest_tool import PytestTool

class JudgeAgent(BaseAgent):
    def __init__(self):
        super().__init__(agent_name="Judge", temperature=0.1)

    def evaluate(self, target_dir):
        """Runs tests and decides if the loop should continue."""
        
        # Run Tests
        test_result = PytestTool.run_tests(target_dir)
        
        success = test_result["success"]
        output = test_result["output"]
        
        # Log Result
        self.log(
            action=ActionType.ANALYSIS if success else ActionType.DEBUG,
            details={
                "target_dir": target_dir,
                "test_output_summary": output[-500:] if output else "No output", # snippet
                "passed": success,
                # For DEBUG, we want prompt/response, but here we aren't prompting LLM yet, 
                # just running a tool. 
                # However, strict logging requirements say ANALYSIS/DEBUG/FIX need prompt/response.
                # If we aren't calling LLM, we should probably categorize this carefully or 
                # just use empty strings/placeholders if the logger validates existence.
                # The logger raises ValueError if input_prompt/output_response missing for DEBUG.
                # So we must provide them even if dummy, OR we make the Judge interpret the output with LLM.
                "input_prompt": "EXECUTE_pytest", # System action, effectively
                "output_response": output
            },
            status="SUCCESS" if success else "FAILURE"
        )
        
        return test_result
