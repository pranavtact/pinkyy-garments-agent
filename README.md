# Pinkyy Garments customer support agent

This repository showcases a multi-agent system built using the official **`google-generativeai`** Python SDK. The system orchestrates queries for **Pinkyy Garments**, a retail store based in Salem, Tamil Nadu, that sells ladies and kids apparel (excluding sarees) and provides specialized tailoring services for ladies and kids/school uniforms.

## Features

1. **Multi-Agent Routing**: Uses system instructions to analyze incoming user queries and dynamically route them to the specialized Sales Agent or Tailoring Agent.
2. **Automatic Function Calling**: Demonstrates integrating native Python tools (`check_tailoring_slots`) directly into the Gemini model. When a user asks about booking availability, the model executes the function and responds with accurate data automatically.
3. **Guardrails**: System instructions restrict sales to ladies and kids dresses (specifically enforcing "NO sarees" policy).

## Requirements

- Python 3.10+
- `google-generativeai` library

## Setup Instructions

1. **Clone or download the project** and navigate to this folder:
   ```bash
   cd pinkyy-garments-agent
   ```

2. **Install dependencies**:
   ```bash
   pip install google-generativeai
   ```

3. **Configure Environment Variables**:
   Create a file named `.env` in this directory (it is ignored by Git):
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Run the Script**:
   ```bash
   python agent.py
   ```

## Code Walkthrough

The script uses a router model to direct queries based on the customer's intent:

```python
# Check tailoring slot availability function
def check_tailoring_slots(date_str: str) -> str:
    """Check tailoring booking slots for uniform or dress stitching at Pinkyy Garments."""
    return f"Slots are AVAILABLE on {date_str} for tailoring school uniforms and ladies dresses."

# Passing python tools to the GenerativeModel:
self.tailor = genai.GenerativeModel(
    "gemini-2.5-flash", 
    system_instruction=TAILOR_INST, 
    tools=[check_tailoring_slots]
)

# Start a chat session with automatic function calling enabled:
chat = self.tailor.start_chat(enable_automatic_function_calling=True)
response = chat.send_message("Can I book a tailoring slot for school uniforms on 2026-07-10?")
```

## How to push to your GitHub Profile

Since this repository is already initialized locally as a Git project, you can easily push it to your GitHub profile by following these steps:

1. Create a new, blank repository on GitHub (do **not** check "Initialize this repository with a README" or add a gitignore, as those are already here).
2. Run the following commands in your terminal:
   ```bash
   # Add your GitHub repository remote
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
   
   # Rename default branch to main
   git branch -M main
   
   # Push the code to GitHub
   git push -u origin main
   ```
