# AetherSwarm: Autonomous Refactoring Agent System

AetherSwarm is a multi-agent AI system designed to autonomously audit, fix, and verify Python codebases. It leverages Large Language Models (LLMs) to orchestrate a self-healing feedback loop that iteratively improves code quality and correctness.

## 🏗 System Architecture

The system is composed of three specialized agents orchestrated by a central control loop:

### 1. Auditor Agent (`src/agents/auditor.py`)
- **Role**: Static Analysis & Planning.
- **Tools**: `Pylint` (for code quality metrics).
- **Function**: Scans source files, interprets Pylint reports, and generates a structured **Refactoring Plan**. It distinguishes between critical bugs and cosmetic issues.

### 2. Fixer Agent (`src/agents/fixer.py`)
- **Role**: Code Generation & Patching.
- **Function**: Executes the Refactoring Plan. It rewrites file contents to resolve identified issues while maintaining functional logic. It can also accept error logs from the Judge to perform targeted hotfixes.

### 3. Judge Agent (`src/agents/judge.py`)
- **Role**: Verification & Quality Assurance.
- **Tools**: `Pytest` (for unit testing).
- **Function**: executes the test suite in the sandbox. It provides binary feedback (PASS/FAIL) and captures detailed stack traces to feed back into the repair loop.

## 🔄 The Feedback Loop (`main.py`)

The system operates on a **Analyze → Fix → Verify** cycle:

1.  **Initialization**: Target directory is scanned for Python files.
2.  **Phase 1 (Audit)**: The Auditor scans each file and the Fixer applies initial improvements.
3.  **Phase 2 (Self-Healing)**:
    *   The Judge runs the test suite.
    *   **If Success**: The mission concludes.
    *   **If Failure**: The error logs are fed back to the Fixer.
    *   The loop repeats (up to 10 iterations) until tests pass or the limit is reached.

## 🛠 Technical Stack

- **Orchestration**: Python `main.py` entry point.
- **LLM Integration**: `LangChain` + `Google Gemini` (gemini-2.5-flash).
- **Analysis Tools**:
    - `pylint` (Static Analysis)
    - `pytest` (Dynamic Testing)
- **Infrastructure**:
    - **Sandbox**: Isolated directory (`sandbox/`) for safely modifying code.
    - **FileOps**: Secure file read/write operations.
    - **Telemetry**: Structued logging (`src/utils/logger.py`) for auditing agent decisions.

## 🚀 Setup & Usage

1.  **Environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # or venv\Scripts\activate on Windows
    pip install -r requirements.txt
    ```

2.  **Configuration**:
    Set `GOOGLE_API_KEY` in `.env`.

3.  **Execution**:
    ```bash
    python main.py --target_dir ./sandbox/demo
    ```
