class HealthcareCopilotError(Exception):
    """Base class for all exceptions in the Healthcare Copilot."""
    def __init__(self, message="An internal error occurred in the Healthcare Copilot"):
        self.message = message
        super().__init__(self.message)

class ClinicalAIError(HealthcareCopilotError):
    """Raised when the GenAI model fails to generate a response or returns an error."""
    def __init__(self, message="GenAI analysis failed", status_code=None, model_error=""):
        self.status_code = status_code
        self.model_error = model_error
        full_message = f"{message} (Model Error: {model_error})" if model_error else message
        super().__init__(full_message)

class FileProcessingError(HealthcareCopilotError):
    """Raised when text extraction from a clinical document fails."""
    def __init__(self, message="Failed to process clinical document", file_name=None):
        self.file_name = file_name
        full_message = f"{message} [{file_name}]" if file_name else message
        super().__init__(full_message)

class ConfigurationError(HealthcareCopilotError):
    """Raised when required environment variables or configurations are missing."""
    pass
