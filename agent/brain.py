import os
import json
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv
from .prompts import SYSTEM_PROMPT, ESC_SUMMARY_PROMPT
from .kb_engine import kb_engine

load_dotenv()

# Configure GenAI
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    print("WARNING: GOOGLE_API_KEY not found in environment.")

class SupportBrain:
    def __init__(self, model_name="gemini-1.5-flash"):
        self.model = genai.GenerativeModel(model_name)
        
    def process_query(self, query, image=None):
        """Processes a multi-modal query and returns structured analysis."""
        
        # 1. Retrieve Knowledge Base context
        kb_context = kb_engine.search(query)
        
        # 2. Prepare Prompt
        full_prompt = f"{SYSTEM_PROMPT}\n\nKNOWLEDGE BASE CONTEXT:\n{kb_context}\n\nUSER QUERY: {query}"
        
        # 3. Handle Multi-modal input
        inputs = [full_prompt]
        if image:
            inputs.append(image)
            
        try:
            response = self.model.generate_content(inputs)
            # Clean response for JSON parsing
            clean_text = response.text.strip()
            if "```json" in clean_text:
                clean_text = clean_text.split("```json")[1].split("```")[0].strip()
            elif "```" in clean_text:
                clean_text = clean_text.split("```")[1].split("```")[0].strip()
            
            analysis = json.loads(clean_text)
            return analysis
        except Exception as e:
            return {
                "error": f"Failed to process query: {str(e)}",
                "recommended_action": "Escalate",
                "solution": "The system encountered an error. Please escalate to a human agent.",
                "status_summary": "System error during processing."
            }

    def generate_escalation_summary(self, ticket):
        """Generates a summary for human agents."""
        prompt = f"{ESC_SUMMARY_PROMPT}\n\nUSER QUERY: {ticket.user_query}\nAI ANALYSIS: {json.dumps(ticket.analysis)}"
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating summary: {str(e)}"

# Singleton brain instance
support_brain = SupportBrain()
