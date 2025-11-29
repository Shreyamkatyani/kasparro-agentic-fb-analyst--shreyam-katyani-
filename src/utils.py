import os
import yaml
import json
import logging
import google.generativeai as genai
from datetime import datetime

# Setup Logging
if not os.path.exists('logs'):
    os.makedirs('logs')

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f"logs/trace_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("Kasparro")

def load_config(path="config/config.yaml"):
    with open(path, 'r') as f:
        return yaml.safe_load(f)

class LLMClient:
    def __init__(self, config):
        self.api_key = os.environ.get("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found.")
        
        genai.configure(api_key=self.api_key)
        self.model_name = config.get("gemini_model", "gemini-2.0-flash")
        self.model = genai.GenerativeModel(self.model_name)
        logger.info(f"LLM Client initialized with model: {self.model_name}")

    def generate(self, prompt, system_prompt=""):
        try:
            full_prompt = f"{system_prompt}\n\n{prompt}"
            response = self.model.generate_content(full_prompt)
            text = response.text
            return self._clean_response(text)
        except Exception as e:
            logger.error(f"LLM Generation Error: {e}")
            return "{}"

    def _clean_response(self, text):
        if "```json" in text:
            text = text.replace("```json", "").replace("```", "")
        elif "```" in text:
            text = text.replace("```", "")
        return text.strip()

def load_prompt(name):
    path = f"prompts/{name}.md"
    try:
        with open(path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        logger.error(f"Prompt file not found: {path}")
        return ""
