import os
from dotenv import load_dotenv

# Define the path to the .env file relative to this script
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(dotenv_path=dotenv_path)

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    
    # Clinical Analysis Prompts
    SOAP_PROMPT = """
    You are an expert clinical scribe. Analyze the following medical history and symptoms document to generate a structured SOAP note.
    
    S (Subjective): Patient's complaints, history, and symptoms.
    O (Objective): Physical exam findings, vital signs, or lab data mentioned.
    A (Assessment): Potential diagnosis or clinical reasoning based on findings.
    P (Plan): Suggested next steps, medications, labs, or follow-ups.
    
    Document Content: {transcript}
    """
    
    ICD_PROMPT = """
    Analyze the following medical history and symptoms document and suggest the most relevant ICD-10/ICD-11 diagnosis codes with brief descriptions.
    
    Document Content: {transcript}
    """
    
    RX_PROMPT = """
    Identify any medications mentioned in the medical history or planned treatments described in the document. Draft a prescription list including dosage and frequency if available.
    
    Document Content: {transcript}
    """
    
    PATIENT_EXPLANATION_PROMPT = """
    Summarize the patient's medical history and current symptoms in simple, compassionate, non-medical language. 
    Explain "What we found" and "What the plan is" in a patient-friendly way.
    
    Document Content: {transcript}
    """
    
    NAME_PROMPT = """
    Extract the patient's full name from the following clinical document. 
    If found, return only the name (e.g., "John Doe"). 
    If not found, return "Patient".
    
    Document Content: {transcript}
    """
