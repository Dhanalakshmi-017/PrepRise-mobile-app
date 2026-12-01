HEAD
# PrepRise — Placement Preparation Platform & AI Interview Engine

Comprehensive placement preparation suite featuring:
- **Interactive MCQ Exam Engine** with instant feedback and solution reviews
- **Coding Practice IDE** supporting Python, C, Java, and C++ with real-time test case execution
- **Data Structures & Algorithms (DSA)** roadmap, visualizers, and problem solvers
- **AI Technical Interview Round** with real-time speech-to-text, audio/video analysis, and evaluation
- **AI HR Mock Interview Engine** (Basic, Role-Based, Resume-Based)
- **ATS Resume Evaluator & Job Description Matcher**
- **Mobile PWA & Native Full Screen Support** (⛶)
- **Light & Dark Cosmic Mode Themes**

---

## 🚀 How to Run in VS Code

### Step 1: Open in VS Code
Open VS Code, select **File > Open Folder...**, and choose this `PrepRise` directory.

### Step 2: Run the Server
Open the integrated terminal in VS Code (`Ctrl + ~` or **Terminal > New Terminal**) and run:

```bash
python server.py
```
*(Alternatively, you can run `npm run dev`)*

### Step 3: Open in Browser
- **On your Computer / Laptop:** Open [http://localhost:8000/](http://localhost:8000/)
- **On your Mobile Phone:** Open `http://<YOUR_LAPTOP_IP>:8000/` (make sure both are on the same Wi-Fi)

---

## 📱 Full Screen Mode
Click or tap the **⛶** icon in the top-right corner of the header to enter full-screen mode on any device. On mobile phones, this hides the browser address bar for a seamless native app experience.

---

## 🛠️ Project Structure
- `index.html` — Main Single Page Application structure & all screen layouts
- `app.js` — Core application logic, exam engine, interview simulator, navigation state
- `style.css` — Design system, tokens, cosmic themes (Dark/Light), responsive layouts
- `server.py` — Python backend server with static hosting & AI REST endpoints
- `resume_service.py` — Resume parsing, ATS scoring & JD match engine
- `tech_interview_service.py` — Dynamic technical interview generation & evaluation
- `gemini_service.py` — AI integration for dynamic evaluation & feedback
---

## 🎯 Deterministic ATS & JD Keyword Engine

The "Quick ATS Keyword Check" and Resume Matcher use a 100% deterministic, explainable, rule-based scoring engine (`ats_engine.js` & `ats_engine.py`) with zero random numbers or LLM scoring hallucinations.

### 📐 Scoring Formulas

1. **JD Match % (Keyword Score)**:
   $$\text{JD Match} = 65 \times \text{Avg}(\text{Mandatory Requirements}) + 35 \times \text{Avg}(\text{Preferred Requirements})$$
   - **MATCHED**: `1.0` (or `0.85` if listed in Skills section only without project/experience evidence)
   - **PARTIAL**: `0.5` (parent technology evidenced, but specific requested service absent, e.g. AWS present for AWS EC2/S3)
   - **MISSING**: `0.0`
   - **Either/Or Groups**: Evaluated as single requirement units (e.g. `JWT or OAuth` is fully satisfied if the candidate has JWT).

2. **ATS Compatibility Score (0–100)**:
   $$\text{ATS Score} = 60\% \times \text{JD Match} + 15\% \times \text{Contact} + 15\% \times \text{Sections} + 10\% \times \text{Formatting}$$
   - **Contact (15 pts)**: Email (5 pts), Phone (5 pts), LinkedIn/GitHub (5 pts).
   - **Sections (15 pts)**: Summary, Education, Skills, Experience, Projects, Certifications (2.5 pts each).
   - **Formatting (10 pts)**: Bullet points (3 pts), Quantified metrics (4 pts), Readable length (3 pts).

### 🛠️ Extending the Skill Dictionary (`skills_dictionary.json`)

To add new technical skills or frameworks, add an entry to [skills_dictionary.json](file:///c:/Users/dhivy/OneDrive/Desktop/PrepRise/skills_dictionary.json):

```json
{
  "name": "FastAPI",
  "category": "Backend",
  "aliases": ["fastapi", "fast-api"],
  "parent": "Python"
}
```

- `name`: Exact canonical display casing (e.g. `AWS EC2`, `CI/CD`, `PyTest`, `Node.js`).
- `category`: Category group (`Languages`, `Backend`, `Databases`, `Concepts`, `Auth`, `DevOps/Cloud`, `Testing`, `Frontend`).
- `aliases`: Lowercase tokens and synonyms matched via word-boundary regexes.
- `parent` *(optional)*: Parent technology used for partial credit mapping when sub-services are requested.

### 🧪 Running Unit Tests

Run the test suite confirming all 13 core assertions:

```bash
node test_ats_engine.js
```


# PrepRise-mobile-app
PrepRise is an AI-powered placement preparation platform that helps students become career-ready through mock interviews, ATS resume analysis, coding and DSA practice, personalized AI feedback, career assistance, and performance tracking. Prepare smarter, practice better, and perform confidently.
 be49d1c190ad1b2b0498480152e1e159f96c791e
