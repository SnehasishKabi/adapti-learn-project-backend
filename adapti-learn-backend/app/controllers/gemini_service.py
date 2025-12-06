"""
Google Gemini service for generating Mermaid diagrams.
Handles API communication and prompt engineering.
"""
import google.generativeai as genai
from typing import Optional

# --------------------------------------------
# ⚠️ WARNING: Hardcoding is only for local testing.
# Do NOT commit or deploy this key publicly.
# --------------------------------------------
API_KEY = "AIzaSyCV0e32wD13rEuln96mwMTfK344fYvKOEM"  # Replace with secure retrieval in production

# Configure Gemini API
genai.configure(api_key=API_KEY)

# Use Gemini 1.5 Pro or Flash (use 1.5 for better availability)
MODEL_NAME = "gemini-2.5-flash"
model = genai.GenerativeModel(MODEL_NAME)

# Generation configuration
generation_config = {
    "temperature": 0.7,   # balanced creativity
    "top_p": 0.9,
    "top_k": 40,
    "max_output_tokens": 2048,
}

def create_mermaid_prompt(topic: str, layout: str = "TD") -> str:
    """
    Create specialized prompt for Mermaid flowchart generation.
    """
    layout = "LR" if str(layout).upper() == "LR" else "TD"
    return f"""You are an expert educational diagram creator. Generate a Mermaid flowchart that explains "{topic}" for visual learners.

CRITICAL REQUIREMENTS:
1. Start EXACTLY with: flowchart {layout}
2. Create 6-12 nodes maximum (keep it concise)
3. Each node label must be ≤6 words
4. Use these shapes appropriately:
   - ( ) for Start/End points
   - [ ] for Processes/Steps
   - {{ }} for Decisions/Questions
   - [( )] for Key Concepts
5. Use --> for connections
6. For decisions, add edge labels like |Yes| or |No|
7. Return ONLY the Mermaid code - no explanation, no backticks, no ```mermaid

Example format:
flowchart {layout}
  A([Start]) --> B[Load BIOS]
  B --> C{{OS Installed?}}
  C -->|Yes| D[(Load Kernel)]
  C -->|No| E[Error Message]
  D --> F[Initialize Drivers]
  F --> G([System Ready])
"""

async def generate_mermaid_diagram(topic: str, layout: str = "TD", timeout: int = 30) -> Optional[str]:
    """
    Generate Mermaid flowchart code using Gemini API.
    """
    try:
        prompt = create_mermaid_prompt(topic, layout)
        response = model.generate_content(
            prompt,
            generation_config=generation_config,
            request_options={"timeout": timeout}
        )

        # Extract text from response
        if not response or not response.text:
            raise Exception("Empty response from Gemini API")

        return response.text.strip()

    except Exception as e:
        print(f"[Gemini] Error: {e}")
        raise Exception(f"Failed to generate diagram: {e}")
