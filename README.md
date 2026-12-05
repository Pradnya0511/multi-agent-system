# AI Multi-Agent Collaboration System

Two AI agents (**Planner Agent** and **Reviewer Agent**) collaborate to complete a task while a **Coordinator** manages delegation and combines their outputs.

## Architecture
- **User Task** → **Coordinator** (delegates task and manages flow)
- **Planner Agent**: Creates the initial draft.
- **Reviewer Agent**: Reviews the draft for clarity, completeness, and accuracy, and produces an improved final version.
- **Coordinator** → **Final Output**

## Setup (Local Machine)
1. Clone the repository:
   ```bash
   git clone [https://github.com/Pradnya0511/multi-agent-system.git](https://github.com/Pradnya0511/multi-agent-system.git)
   cd multi-agent-system
