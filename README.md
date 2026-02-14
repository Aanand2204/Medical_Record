# Healthcare Copilot for Clinicians 🩺

Imagine reducing 2 hours of paperwork to 10 minutes. This project is a GenAI layer that understands clinical workflows, extracts insights from medical history, and automates structured documentation.

## 🚀 Key Features
- **Smart Document Processing**: Upload clinical PDFs or TXTs for instant text extraction.
- **Automated SOAP Notes**: Transform unstructured histories into Subjective, Objective, Assessment, and Plan summaries.
- **Clinical Coding**: Suggested ICD-10/11 diagnosis codes.
- **Prescription Drafting**: Auto-extract medications and treatment plans.
- **Patient Guide**: Generate compassionate, simple explanations for patients.

## 💻 Tech Stack
- **Frontend**: Streamlit
- **Language**: Python 3.12
- **AI Engine**: Google Gemini Pro (REST API)
- **Library**: `pypdf`, `python-dotenv`, `requests`

## 🛠️ Installation & Setup
1. Clone the repository.
2. Create a `.env` file from the template and add your `GOOGLE_API_KEY`.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   streamlit run app.py
   ```

## 📂 Project Structure
- `app.py`: Main dashboard and UI logic.
- `src/ai_copilot.py`: REST-based AI reasoning engine.
- `src/file_processor.py`: PDF and text extraction logic.
- `src/logger.py`: Centralized system logging.
- `src/exceptions.py`: Custom clinical error handling.
- `src/config.py`: Prompt templates and app settings.

---
*Built for the GenAI Healthcare Hackathon.*
