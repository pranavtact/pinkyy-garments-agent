# Copyright (c) 2026 Pinkyy Garments LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import google.generativeai as genai

# Configure SDK
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

# Define a tailoring function (tool) that Gemini can call
def check_tailoring_slots(date_str: str) -> str:
    """Check tailoring booking slots for uniform or dress stitching at Pinkyy Garments.

    Args:
        date_str: The booking date in YYYY-MM-DD format.
    """
    return f"Slots are AVAILABLE on {date_str} for tailoring school uniforms and ladies dresses."

# Agent system instructions
SALES_INST = "You are the Pinkyy Garments Sales Agent in Salem, TN. We sell kids & ladies dresses (NO sarees). Be polite and friendly."
TAILOR_INST = "You are the Tailoring Agent at Pinkyy Garments. We stitch ladies dresses & school/kids uniforms. Check slot availability."

class PinkyyAgentHandler:
    def __init__(self):
        self.sales = genai.GenerativeModel("gemini-2.5-flash", system_instruction=SALES_INST)
        # Pass the tool to the tailoring agent
        self.tailor = genai.GenerativeModel("gemini-2.5-flash", system_instruction=TAILOR_INST, tools=[check_tailoring_slots])
        self.router = genai.GenerativeModel("gemini-2.5-flash", system_instruction="Route query: SALES or TAILORING. Return ONLY the single word.")

    def handle(self, query: str) -> str:
        route = self.router.generate_content(query).text.strip().upper()
        if "TAILORING" in route:
            # Enable automatic function calling so the SDK handles tool execution internally
            chat = self.tailor.start_chat(enable_automatic_function_calling=True)
            return chat.send_message(query).text
        return self.sales.generate_content(query).text

if __name__ == "__main__":
    handler = PinkyyAgentHandler()
    print("User: Do you sell sarees?")
    print("Agent:", handler.handle("Do you sell sarees?"))
    print("\nUser: Can I book a tailoring slot for school uniforms on 2026-07-10?")
    print("Agent:", handler.handle("Can I book a tailoring slot for school uniforms on 2026-07-10?"))
