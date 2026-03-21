# Feedback Assistant

Feedback Assistant is an automated tool designed for programming mentors and educators. It streamlines the process of generating detailed, structured, and professional feedback for both educational managers and students. 

By leveraging an AI agent (via OpenCode) and a Python document generator, it takes arbitrary text notes about a student's progress and transforms them into a beautiful, standardized Microsoft Word (`.docx`) report.

## Features

* **AI-Powered Analysis**: Utilizes a specialized OpenCode agent (`feedback-mentor`) configured to act as an experienced Python mentor and pedagogical expert.
* **Dual Feedback Generation**: Automatically generates two types of feedback from the same input:
  * **Managerial Feedback**: Highly structured, objective metrics across 8 different categories (theory, practice, independence, etc.) with positive/neutral/negative markers.
  * **Student Feedback**: Motivational, "burger-method" style feedback (Praise -> Areas for growth -> Motivation) tailored to the student's age and progress.
* **Word Document Export**: A Python script (`json_to_docx.py`) that converts the AI-generated JSON into a cleanly formatted Microsoft Word document with color-coded bullet points and structured sections.
* **Batch Script Wrapper**: Includes a handy Windows `.bat` file for quick and easy document generation from the command line.

## Prerequisites

* **Python 3.10+** (Required for `match-case` syntax used in the generator script)
* **OpenCode CLI** (To run the `feedback-mentor` agent)
* Microsoft Windows (for the `.bat` wrapper, though the python script is cross-platform)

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

### 1. Generating Feedback via OpenCode
Use the OpenCode CLI to interact with the pre-configured feedback mentor agent. 

**For one file**:
```bash
/make-feedback @file\path.txt
```

**For group files**:
```bash
/make-feedback-group @directory\path
```

### 2. Manual Document Generation
If you have a pre-existing JSON file that matches the required schema, you can manually generate the Word document using the provided batch script:

```cmd
.\json_to_docx.bat path\to\your\feedback.json
```

Or by directly invoking the Python script (useful for cross-platform usage):
```bash
python scripts/json_to_docx.py path/to/your/feedback.json
```

**Optional Arguments:**
* `--dir`: Specify a custom output directory (defaults to `feedbacks/output`).
* `--json_parent_name_on`: Creates a subfolder in the output directory that matches the parent folder name of the input JSON file.

## Project Structure

* `agents/feedback-mentor.txt`: The system prompt detailing the persona, rules, and JSON schema for the AI mentor.
* `scripts/json_to_docx.py`: The core Python script that parses the JSON and builds the Word document using `python-docx`.
* `json_to_docx.bat`: Windows batch wrapper for easy script execution.
* `feedbacks/`: The default output directory for generated `.docx` files.
* `opencode.json`: OpenCode configuration file defining the agent and its permissions.

## Customization

* **Prompt**: You can refine the AI's feedback generation logic by editing `agents/feedback-mentor.txt`.
* **DOCX Styling**: To change fonts, colors, or layout, modify the `scripts/json_to_docx.py` file. It uses `python-docx` for document generation.

## License

See the [LICENSE](LICENSE) file in the repository root for details.
