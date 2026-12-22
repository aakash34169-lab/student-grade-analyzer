# Student Grade Analyzer Using Python

A beginner-friendly academic project built with **Python, Flask, HTML and CSS**.

## Features
- Collects student name, roll number and marks in five subjects.
- Validates that each mark is a whole number from 0 to 100.
- Calculates total marks and average.
- Assigns grade and Pass/Fail status.
- A student must score at least 35 in **every subject** to pass.
- Displays subject-wise performance bars.
- Downloads the result as a CSV report.

## Grade rules
| Condition | Grade |
|---|---|
| Any subject below 35 | F (Fail) |
| Average 90–100 | A+ |
| Average 80–89.99 | A |
| Average 70–79.99 | B |
| Average 60–69.99 | C |
| Average 50–59.99 | D |
| Average 35–49.99 | E |

These are the project's sample grading rules. Change them in `calculate_result()` in `app.py` if your college uses a different system.

## Requirements
- Python 3.10 or newer
- VS Code (recommended) or another code editor
- Internet is not required to run the app; Google Fonts are optional and fall back to system fonts.

## Run on Windows
1. Extract the ZIP file.
2. Open the extracted `student_grade_analyzer` folder in VS Code.
3. Open Terminal in VS Code.
4. Create a virtual environment:

   ```bash
   py -m venv venv
   ```

5. Activate it:

   ```bash
   venv\\Scripts\\activate
   ```

6. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

7. Start the application:

   ```bash
   python app.py
   ```

8. Open this address in Chrome:

   `http://127.0.0.1:5000`

## Run on macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Then open `http://127.0.0.1:5000` in your browser.

## Project structure
```text
student_grade_analyzer/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Suggested test cases
| Test | Marks in all five subjects | Expected |
|---|---|---|
| High score | 95, 92, 90, 94, 96 | A+ / Pass |
| Average score | 65, 62, 68, 61, 64 | C / Pass |
| Minimum pass | 35, 35, 35, 35, 35 | E / Pass |
| One failed subject | 80, 75, 30, 85, 90 | F / Fail |

## GitHub submission
Create a new public GitHub repository named `student-grade-analyzer`, then upload the project files (do not upload the `venv` folder). Add this README as the repository description/documentation.

## LinkedIn post draft
I completed my Python project, **Student Grade Analyzer Using Python**.

The application accepts student marks, calculates total and average, determines grades and pass/fail status, and generates a downloadable CSV report. I built it using Python, Flask, HTML and CSS.

This project helped me practise Python fundamentals, input validation, conditional statements, functions, and basic web development.

#Python #Flask #StudentProject #LearningByDoing
