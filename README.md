
   Multi-Agent System

An AI-powered application where multiple intelligent agents collaborate to complete tasks.

1. Project Overview

The Multi-Agent System is a Python-based application that uses multiple AI agents to work together and complete a given task.

Each agent has a specific responsibility. The Planner Agent creates an initial draft, the Reviewer Agent checks and improves the output, and the Coordinator manages the complete workflow.

The application uses the OpenAI API to generate AI-powered responses.

2. Project Objective

The main objectives are:

- Build a multi-agent AI application.
- Divide complex tasks into smaller responsibilities.
- Allow different agents to collaborate.
- Generate an initial response using the Planner Agent.
- Review and improve responses using the Reviewer Agent.
- Coordinate communication between agents.

3. Technologies Used

- Python: Main programming language.
- OpenAI API: Connects the application to an AI model.
- python-dotenv: Manages environment variables.
- OOP: Organizes the application using classes and objects.
- JSON: Can be used for structured data exchange.

4. Main Features

- Multiple specialized AI agents.
- Planner Agent for initial task processing.
- Reviewer Agent for checking and improving output.
- Coordinator for managing agent communication.
- Reusable agent structure using object-oriented programming.
- AI-powered response generation.
- Environment-based API key configuration.

5. Agent Architecture

Planner Agent

- Receives the assigned task.
- Understands the user's requirements.
- Generates the initial draft or plan.

Reviewer Agent

- Receives the Planner Agent's output.
- Checks the generated content.
- Identifies missing information.
- Suggests improvements.

Coordinator

- Manages the complete workflow.
- Delegates tasks to different agents.
- Collects agent responses.
- Returns the final result.

6. Project Workflow

1. User provides a task.
2. Coordinator receives the task.
3. Planner Agent generates the initial output.
4. Reviewer Agent evaluates the output.
5. Reviewer provides suggestions for improvement.
6. Coordinator collects the results.
7. The application returns the final reviewed output.

7. Installation and Setup

Step 1: Clone the repository

git clone https://github.com/Pradnya0511/multi-agent-system.git

Step 2: Open the project folder

cd multi-agent-system

Step 3: Create a virtual environment

python -m venv .venv

Step 4: Activate the virtual environment

For Windows PowerShell:

.\.venv\Scripts\Activate.ps1

Step 5: Install dependencies

pip install -r requirements.txt

8. API Key Configuration

The application requires an OpenAI API key if it uses the OpenAI API.

Create a ".env" file in the project directory.

Add:

OPENAI_API_KEY=your_openai_api_key

Keep your API key private. Never upload your actual ".env" file to GitHub.

9. Run the Application

Run the main Python file:

python main.py

Follow the instructions displayed in the terminal to provide your task.

10. Example Task

Input:

Create a 7-day Python learning plan for a complete beginner.

Expected workflow:

User Task
    |
    v
Coordinator
    |
    v
Planner Agent
    |
    v
Initial Draft
    |
    v
Reviewer Agent
    |
    v
Reviewed Output
    |
    v
Final Result

11. Important Concepts

- AI Agent: A software component that uses AI to perform a particular task.
- Multi-Agent System: Multiple agents collaborating to complete a task.
- Coordinator: Manages the agents and their workflow.
- Orchestration: Coordinates the execution of multiple agents.
- Delegation: Assigning tasks to specialized agents.
- Prompt: An instruction provided to an AI model.
- API: Allows different applications to communicate.
- OOP: Object-Oriented Programming.

12. Limitations

- AI-generated responses may sometimes contain incorrect information.
- The quality of responses depends on the AI model.
- API availability and usage limits may affect execution.
- The current system uses a defined agent workflow.

13. Future Improvements

- Add more specialized AI agents.
- Introduce a Fact Checker Agent.
- Add logging and monitoring.
- Improve error handling.
- Add a web-based user interface.
- Store previous tasks and results.
- Improve agent communication and collaboration.

14. Conclusion

The Multi-Agent System demonstrates how multiple AI agents can collaborate to complete complex tasks.

It uses Python, OpenAI API and Object-Oriented Programming concepts to create a modular AI application.

This project demonstrates practical knowledge of AI agents, prompt engineering, API integration, task delegation and workflow orchestration.

Project Status: Learning Project. 