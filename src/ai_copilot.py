import requests
import json
from .config import Config
from .logger import logger
from .exceptions import ClinicalAIError

class AICopilot:
    def __init__(self):
        self.api_key = Config.GOOGLE_API_KEY
        if not self.api_key:
            logger.error("GOOGLE_API_KEY not found during AICopilot initialization.")
            # We skip raising here to allow the instance to exist, 
            # but _call_llm will catch the missing key.

    def _call_llm(self, prompt, transcript):
        if not self.api_key:
            logger.error("Attempted to call LLM without API key.")
            raise ClinicalAIError("Missing Google API Key")
        
        # Try multiple models in order of preference based on diagnosed list
        models_to_try = [
            "gemini-2.5-flash",
            "gemini-2.0-flash",
            "gemini-2.5-flash-lite",
            "gemini-2.0-flash-lite",
            "gemini-flash-latest",
            "gemini-pro-latest"
        ]
        
        # Try both v1 and v1beta endpoints
        api_versions = ["v1", "v1beta"]
        
        last_error = ""
        is_quota_error = False
        
        for model in models_to_try:
            for version in api_versions:
                url = f"https://generativelanguage.googleapis.com/{version}/models/{model}:generateContent?key={self.api_key}"
                
                headers = {
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "contents": [
                        {
                            "parts": [
                                {"text": prompt.format(transcript=transcript)}
                            ]
                        }
                    ],
                    "generationConfig": {
                        "temperature": 0.2,
                        "topP": 0.8,
                        "topK": 40
                    }
                }
                
                try:
                    logger.info(f"Attempting GenAI analysis using {model} ({version} endpoint)")
                    response = requests.post(url, headers=headers, json=payload, timeout=30)
                    
                    if response.status_code == 200:
                        data = response.json()
                        if 'candidates' in data and len(data['candidates']) > 0:
                            logger.info(f"GenAI Success with {model}")
                            return data['candidates'][0]['content']['parts'][0]['text']
                        else:
                            last_error = f"{version}/{model}: Empty response"
                            logger.warning(last_error)
                            continue
                    elif response.status_code == 429:
                        is_quota_error = True
                        last_error = f"{version}/{model}: 429 - Quota Exceeded"
                        logger.warning(last_error)
                        continue
                    else:
                        try:
                            data = response.json()
                            error_msg = data.get('error', {}).get('message', response.text)
                        except:
                            error_msg = response.text
                        last_error = f"{version}/{model}: {response.status_code} - {error_msg}"
                        logger.warning(last_error)
                        continue
                        
                except Exception as e:
                    last_error = f"{version}/{model}: Request failed - {str(e)}"
                    logger.error(last_error)
                    continue
                
        if is_quota_error:
            logger.error("AI failed due to quota exhaustion.")
            raise ClinicalAIError("AI Quota exceeded. The free tier has limits—please wait 30-60 seconds and try again.", status_code=429)
            
        logger.error(f"All GenAI models failed. Final error: {last_error}")
        raise ClinicalAIError("AI failed to generate response. Please check logs for details.", model_error=last_error)

    def generate_soap_summary(self, transcript):
        return self._call_llm(Config.SOAP_PROMPT, transcript)

    def suggest_icd_codes(self, transcript):
        return self._call_llm(Config.ICD_PROMPT, transcript)

    def draft_prescriptions(self, transcript):
        return self._call_llm(Config.RX_PROMPT, transcript)

    def patient_friendly_explanation(self, transcript):
        return self._call_llm(Config.PATIENT_EXPLANATION_PROMPT, transcript)

    def extract_patient_name(self, transcript):
        """Extracts the patient's name for file naming."""
        name = self._call_llm(Config.NAME_PROMPT, transcript)
        # Basic sanitization
        return name.strip().replace(" ", "_").replace("/", "-")
