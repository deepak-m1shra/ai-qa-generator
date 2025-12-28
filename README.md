# AI QA Automation Generator 🤖

**Turn JIRA Requirements into Automation Code instantly.**

This system uses Generative AI (RAG) and Semantic Code Analysis to automate the lifecycle of a Software Development Engineer in Test (SDET).

## 🌟 Key Features

*   **JIRA -> Gherkin**: semantic generation of BDD Feature files from requirements.
*   **Text -> Code**: Generation of Python/Selenium Step Definitions.
*   **Semantic Awareness**: Uses **AST Analysis** to "read" your existing `Page Objects` and reuse them, avoiding code duplication.
*   **Self-Healing**: Automatically catches and fixes Python syntax errors in generated code.
*   **Web UI**: A clean **Streamlit** dashboard for easy interaction.

## 🏗 Architecture

1.  **Ingestion**: Loads `Docs` (PDF/Txt), `Features`, and `Code` into a Vector Database (`ChromaDB`).
2.  **Understanding**: Parses Python code into a **Dependency Graph** (Step -> Page -> Method).
3.  **Retrieval**: Finds relevant existing Pages/Steps when a new requirement comes in.
4.  **Generation**: Uses **Gemini 2.0 Flash** to write the test case and code.
5.  **Healing**: Verifies the code compiles before returning it.

## 🚀 Quick Start

### Prerequisites
*   Python 3.10+
*   Gemini API Key

### Installation

1.  **Clone the repo**:
    ```bash
    git clone qa-gen-ai
    cd qa-gen-ai
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment**:
    Create a `.env` file:
    ```bash
    GEMINI_API_KEY=your_api_key_here
    ```

4.  **Run the App**:
    ```bash
    streamlit run src/app.py
    ```

## 📂 Project Structure

*   `src/`
    *   `app.py`: Streamlit Web UI Entry Point.
    *   `main.py`: The `AutomationPipeline` Orchestrator.
    *   `ingestion/`: Modules for parsing Docs and AST Analysis of Code.
    *   `generation/`: LLM Prompts, Code Generators, and Self-Healer.
*   `data/`
    *   `docs/`: Knowledge Base (System Design Docs).
    *   `features/`: Existing Gherkin references.
    *   `code/`: Existing Page Objects (Simulated).

## 🔮 Future Roadmap

*   **CI/CD Integration**: Trigger this pipeline automatically via GitHub Actions / JIRA Webhooks.
*   **Multi-Language Support**: Extend AST Analyzer to support Java or TypeScript implementation.
*   **Code Modding**: Instead of just generating *new* steps, allow the AI to *edit* existing Page Object files to add missing methods.
