# Feedback Assistant

Feedback Assistant is a specialized tool designed for Python programming mentors to automate and structure the process of creating student feedback. It generates professional, dual-purpose reports based on arbitrary input about a student's progress.

## Key Features

- **Dual Reporting**: Generates two distinct types of feedback:
    - **Manager Report**: A structured, analytical assessment focusing on progress, discipline, and technical skills (Theory, Practice, Independence, etc.).
    - **Student Feedback**: A motivational, 3-paragraph report using the "burger" method (praise-criticism-motivation).
- **Format Conversion**: Automatically converts generated JSON data into professionally formatted DOCX documents.
- **Smart Formatting**: Handles different age groups (14-55) and adjusts tone and address (formal/informal) accordingly.
- **Gemini CLI Integration**: Custom commands for seamless workflow within the Gemini ecosystem.

## Project Structure

- `prompts/`: Contains the LLM prompt template (`student-feedback.md`).
- `scripts/`: Python utility scripts (`json_to_docx.py`).
- `feedbacks/`: Default directory for inputs and generated outputs.
- `.gemini/commands/`: Custom Gemini CLI command definitions.

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Shikonohito/feedback-assistant
   cd feedback-assistant
   ```

2. **Set up virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate environment**:
   - **Windows**: `.venv\Scripts\activate`
   - **Linux/macOS**: `source .venv/bin/activate`

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Using Gemini CLI (Recommended)

The project includes a custom command `make-feedback` to automate the entire process. You can provide raw text directly or reference a file:

```bash
# Direct input
gemini make-feedback "Иванов Иван Иванович, 19 лет, 23 дня обучения. Знает циклы, но путается в функциях..."

# Using input from a file (recommended for detailed notes)
gemini make-feedback "@feedbacks/input/student_notes.txt"
```

This command will:
1. Process the input using the `student-feedback.md` prompt.
2. Generate a JSON file in `feedbacks/output/`.
3. Automatically run the conversion script to create a `.docx` report.

### Example Workflow

1. Create a file `feedbacks/input/ivanov.txt` with your observations:
   ```text
   ФИО: Иванов Иван Иванович
   Возраст 19
   С начала обучения прошло дней: 23
   Теоретические знания: знает циклы, синтаксис. Плохо объясняет код.
   Практика: решает простые задачи, сложные — с трудом.
   ...
   ```

2. Run the assistant:
   ```bash
   gemini make-feedback "@feedbacks/input/ivanov.txt"
   ```

3. Find the results in `feedbacks/output/`:
   - `Иванов_Иван_Иванович-2024-02-17.json`
   - `Иванов_Иван_Иванович-2024-02-17.docx`

### Manual Conversion

If you have a JSON feedback file and want to convert it to DOCX manually:

```bash
# Using activated environment
python scripts/json_to_docx.py feedbacks/output/filename.json

# Using specific output directory
python scripts/json_to_docx.py feedbacks/output/filename.json --dir my_custom_output_path
```

## Customization

- **Prompt**: You can refine the feedback generation logic by editing `prompts/student-feedback.md`.
- **DOCX Styling**: To change fonts, colors, or layout, modify the `scripts/json_to_docx.py` file. It uses `python-docx` for document generation.
- **CLI Commands**: Custom command behavior can be adjusted in `.gemini/commands/make-feedback.toml`.

## Requirements

- Python 3.10+
- `python-docx`
- Gemini CLI (for automated workflow)
