import os
from dotenv import load_dotenv
from openai import OpenAI

# Read API settings from the local .env file.
load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


class BaseAgent:
    """Shared connection and helper method for our agents."""

    def __init__(self, role_name):
        self.role_name = role_name
        self.client = OpenAI(api_key=API_KEY)

    def ask_ai(self, instructions, message):
        response = self.client.responses.create(
            model=MODEL,
            instructions=instructions,
            input=message,
        )
        return response.output_text


class PlannerAgent(BaseAgent):
    """Creates a first draft for the user's task."""

    def __init__(self):
        super().__init__("Planner")

    def create_plan(self, task):
        instructions = (
            "You are the Planner Agent. Understand the user's task and create a "
            "clear, organized first draft. Use practical steps and "
            "beginner-friendly language. Do not review your own work."
        )
        return self.ask_ai(instructions, task)


class ReviewerAgent(BaseAgent):
    """Reviews and improves the Planner's draft."""

    def __init__(self):
        super().__init__("Reviewer")

    def review_plan(self, task, draft):
        instructions = (
            "You are the Reviewer Agent. Your role is different from the Planner. "
            "Check the draft for correctness, clarity, completeness, and "
            "usefulness. Identify gaps when appropriate and produce an improved "
            "final version. Do not simply repeat the draft."
        )
        message = (
            f"Original user task:\n{task}\n\n"
            f"Planner's draft:\n{draft}\n\n"
            "Review the draft and provide the improved final answer."
        )
        return self.ask_ai(instructions, message)


class Coordinator:
    """Delegates tasks and coordinates the agents."""

    def __init__(self):
        self.planner = PlannerAgent()
        self.reviewer = ReviewerAgent()

    def run(self, task):
        print("\n[Coordinator] Task received.")
        print("[Coordinator] Delegating task to Planner Agent...")
        draft = self.planner.create_plan(task)
        print("\n[Planner Agent] Draft created.")
        print("[Coordinator] Sending draft to Reviewer Agent...")
        final_result = self.reviewer.review_plan(task, draft)
        print("\n[Reviewer Agent] Review completed.")
        print("\n================ FINAL RESULT ================")
        print(final_result)
        print("==============================================")
        return final_result


def main():
    if not API_KEY or API_KEY == "put_your_own_api_key_here":
        print("API key missing. Add your key to the .env file.")
        return

    print("MULTI-AGENT COLLABORATION SYSTEM")
    task = input("\nEnter a task for the agents: ").strip()
    if not task:
        print("Please enter a task.")
        return

    coordinator = Coordinator()
    coordinator.run(task)


if __name__ == "__main__":
    main()

