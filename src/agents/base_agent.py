import os
from langchain_google_genai import ChatGoogleGenerativeAI
from src.utils.logger import log_experiment, ActionType

class BaseAgent:
    def __init__(self, agent_name, model="gemini-2.5-flash", temperature=0):
        self.agent_name = agent_name
        self.model_name = model
        self.llm = ChatGoogleGenerativeAI(
            model=model,
            temperature=temperature,
            google_api_key=os.environ.get("GOOGLE_API_KEY")
        )

    def log(self, action: ActionType, details: dict, status="SUCCESS"):
        """Wrapper for the centralized logger."""
        log_experiment(
            agent_name=self.agent_name,
            model_used=self.model_name,
            action=action,
            details=details,
            status=status
        )
