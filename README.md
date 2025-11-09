# AI Resume Critique 📝

[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-orange)](https://streamlit.io/)
[![OpenAI](https://img.shields.io/badge/OpenAI-API-blueviolet)](https://openai.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**AI Resume Critique** is a web application that uses AI to analyze resumes and provide actionable feedback to help users enhance their job applications. Built with **Streamlit** and **OpenAI GPT-4**, it evaluates content clarity, skills presentation, experience descriptions, and more.

---

## Features
- **Upload Resumes**: Accepts PDF and TXT formats.
- **Job Role Targeting**: Optional field to tailor feedback for specific roles.
- **AI-Powered Feedback**: Provides clear, structured recommendations.
- **Interactive Web Interface**: Built with Streamlit for easy usage.
- **Extensible**: Can be integrated with other tools or expanded with custom analysis logic.

---

## Getting Started

### Prerequisites
- Python 3.10+
- OpenAI API key

### Installation
1. Clone the repository:
```bash
git clone https://github.com/your-username/ai-resume-critique.git
cd ai-resume-critique
````

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Running the App

```bash
streamlit run app.py
```

* Upload your resume (PDF or TXT).
* Optionally enter the job role you are targeting.
* Click **Analyze Resume** to get AI-powered feedback.

---

## Example Use

1. Upload a resume in PDF format.
2. Enter the job role, e.g., "Software Engineer."
3. Receive structured feedback on:

   * Content clarity and impact
   * Skills presentation
   * Experience descriptions
   * Specific recommendations to tailor your resume

---

## Extending the App

* Add new analysis criteria or AI prompts.
* Integrate additional file formats (e.g., DOCX).
* Enhance the UI with Streamlit components.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

