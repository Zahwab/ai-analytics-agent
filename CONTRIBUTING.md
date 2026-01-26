# 🤝 Contributing to AI Analytics Agent

We love your input! We want to make contributing to this project as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features

## 👩‍💻 Development Workflow

We follow a standard GitHub flow.

```mermaid
graph LR
    Fork[Fork Repository] --> Clone[Clone Locally]
    Clone --> Branch[Create Feature Branch]
    Branch --> Code[Write Code]
    Code --> Test[Run Tests]
    Test --> Push[Push to Origin]
    Push --> PR[Open Pull Request]
    PR --> Review[Code Review]
    Review --> Merge[Merge to Main]
```

### 1. Setup your environment
Ensure you have Python 3.8+ installed.

```bash
# Create a virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 2. Make your changes
- **Style**: We follow PEP 8. Please run `flake8` or `black` before committing.
- **Docstrings**: Add docstrings to all new functions.

### 3. Testing
Currently, we rely on manual testing of the Streamlit interface.
- Run the app: `streamlit run app.py`
- Verify that all tabs (Overview, Predictions, Segments) load without errors.
- Test the chat interface with a few sample queries.

## 🐛 Reporting Bugs

Report bugs using Github's [issue tracker](https://github.com/yourusername/ai-analytics-agent/issues).
Great Bug Reports tend to have:
- A quick summary and/or background
- Steps to reproduce
- What you expected would happen
- What actually happened
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

