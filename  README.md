# 🤖 CodeMate

Offline multi-language code analyzer & auto-doc generator (Python MVP)

---

## Objectives

- Analyze Python code offline for:
  - Syntax errors
  - Total functions & classes
  - Long functions (>20 lines)
  - Unused variables
- Auto-generate skeleton docstrings for functions and classes
- Fully offline, free, and portable
- Lightweight Streamlit UI for quick file upload, analysis, and download
- Extensible for other languages in the future

---

## Installation & Running (Docker)

### Build the Docker image
docker build -t codemate:latest .

Easy Commands:
# Run / start the app
alias run_codemate='docker run -d -p 8501:8501 --name codemate codemate:latest || docker start codemate'

# Stop the app
alias stop_codemate='docker stop codemate'

# Restart the app
alias restart_codemate='docker restart codemate'

Usage:
run_codemate   # Start the app
stop_codemate  # Stop the app
restart_codemate  # Restart the app

Access the app at: http://localhost:8501


Project Structure
CodeMate/
├─ app/
│  └─ main.py
├─ data/
├─ modules/
│  ├─ __init__.py
│  ├─ code_analyzer.py
│  └─ doc_generator.py
├─ Dockerfile
├─ requirements.txt
├─ README.md
├─ scans.csv
├─ scans_backup.csv
├─ train_model.py
└─ venv/


Notes
	•	Fully offline and free to use.
	•	Lightweight dependencies for fast builds.
	•	PYTHONPATH is set in Docker to ensure modules are correctly imported.
	•	Supports multiple programming languages for code analysis.


License

This project is licensed under the MIT License – see the LICENSE file for details.