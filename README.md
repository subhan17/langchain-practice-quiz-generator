# Practice Quiz Generator (LangChain + Google Gemini)

A CLI-based Practice Quiz Generator built with Python, LangChain, and the Google Gemini API. Given any topic, it uses a two-step sequential chain to generate beginner-level multiple-choice questions first, then produces an answer key with detailed explanations.

## How It Works

1. **Question Generation Chain (`question_chain`):** Takes a user-provided `{topic}` and generates 3 beginner-level multiple-choice questions (A–D).
2. **Answer Generation Chain (`answer_chain`):** Takes the generated `{questions}` and produces the correct answers along with beginner-friendly explanations.
3. **Sequential Execution (`SequentialChain`):** Connects both `LLMChain` instances so the output of step 1 automatically flows into step 2.

## Project Structure

```text
.
├── main.py            # Gemini LLM setup, sequential chain, and CLI runner
├── prompts.py         # Separate prompt templates for questions and answers
├── requirements.txt   # Project dependencies
├── .gitignore         # Excludes .env, .venv/, and __pycache__/
└── README.md
```

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate      # macOS/Linux
# .venv\Scripts\activate       # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your Google API key
Create a `.env` file in the project root and add your key from [Google AI Studio](https://aistudio.google.com/):
```env
GOOGLE_API_KEY=your_google_api_key_here
```

## Usage

Run the script from the project root:
```bash
python main.py
```

Enter any topic when prompted (e.g., `Python dictionaries`, `HTTP status codes`, `Photosynthesis`), and type `quit` to exit.

## Tech Stack

- **Python**
- **LangChain** (`PromptTemplate`, `LLMChain`, `SequentialChain`)
- **Google Gemini API** (`gemini-3.5-flash-lite` via `langchain-google-genai`)
- **python-dotenv** for environment variable management

## Upcoming Projects

- **Next:** LangChain project with **Memory** for context-aware conversations
- **Following:** LangChain project with **Tools** for external actions