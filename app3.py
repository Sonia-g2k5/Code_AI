import os
import gradio as gr
from google import genai
from google.genai.errors import APIError
import re

# --- Configuration ---
CODE_MODEL = 'gemini-2.5-flash'
TITLE = "Code Mate-An AI Powered DSA Buddy"
DESCRIPTION = "Enter a request, select a language, and generate the code, complexity analysis, and explanation."
SUPPORTED_LANGUAGES = ["Python", "Java", "C++", "C", "JavaScript", "Go"]

# --- Custom CSS for Creative UI Design ---
custom_css = """
/* Font setup and color variables for a vibrant, dark theme */
:root {
    --font-mono: 'Fira Code', monospace;
    --font-sans: 'Inter', sans-serif;
    --color-primary: #10b981; /* Bright Teal/Emerald */
    --color-accent: #6366f1; /* Indigo for focus/secondary elements */
    --color-background: #1f2937; /* Dark Charcoal/Navy */
    --color-surface: #374151; /* Medium Gray for cards */
    --color-text: #f3f4f6; /* Light Text */
}

/* Apply background and default text color to the body */
body {
    background: var(--color-background);
    color: var(--color-text);
    font-family: var(--font-sans);
}

/* Overall Blocks/Card styling */
.gradio-container {
    background: var(--color-background) !important;
}

.gr-box {
    background-color: var(--color-surface) !important;
    border-radius: 12px;
    /* Neon glow effect with subtle shadow */
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.5), 0 0 10px rgba(16, 185, 129, 0.1); 
    border: 1px solid rgba(255, 255, 255, 0.1);
}

/* Headers */
h2, h3 {
    color: var(--color-primary);
    border-bottom: 2px solid var(--color-primary);
    padding-bottom: 5px;
    margin-bottom: 15px;
    font-family: var(--font-mono);
    font-weight: 700;
}

/* Buttons */
button {
    border-radius: 8px !important;
    font-weight: bold !important;
    transition: all 0.2s ease-in-out;
}

/* Primary Button (Generate) */
.primary button {
    background: var(--color-primary) !important;
    color: #000 !important;
    border: none !important;
    box-shadow: 0 4px 10px rgba(16, 185, 129, 0.4);
}
.primary button:hover {
    background: #059669 !important; /* Darker teal on hover */
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(16, 185, 129, 0.6);
}

/* Textboxes, Code, Dropdowns */
.gr-text-input, .gr-dropdown-input, .gr-code-input {
    background-color: #2c3541 !important; /* Slightly lighter surface for inputs */
    color: var(--color-text) !important;
    border: 1px solid var(--color-primary) !important;
    border-radius: 8px !important;
    box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.6);
}
.gr-text-input:focus, .gr-dropdown-input:focus {
    border-color: var(--color-accent) !important; /* Indigo focus color */
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.5);
}

/* Code Output Specifics */
.code_highlighted pre {
    background-color: #1a222e !important; /* Very dark background for code block */
    border-radius: 8px;
    padding: 15px;
    font-family: var(--font-mono);
}

/* Labels */
.label {
    color: var(--color-text);
    font-weight: 600;
}
"""

# --- Gemini Client Initialization ---
try:
    client = genai.Client()
except Exception as e:
    print(f"Error initializing Gemini client: {e}")
    client = None

# --- Core Function for Code Generation ---
def generate_code_and_analyze(prompt: str, language: str) -> tuple[str, str, str, str]:
    """
    Calls the Gemini API to generate code, complexity, and an explanation.
    """
    if not client:
        error_msg = "Error: Gemini API Key not found. Please set the GEMINI_API_KEY environment variable."
        return error_msg, "N/A", "N/A", error_msg

    language_lower = language.lower().replace('+', 'p') 

    # 1. System instruction: language is dynamically inserted
    system_instruction = (
        f"You are an expert {language} programmer and algorithm analyst. Your task is to provide four distinct pieces of information based on the user's request. "
        f"1. The {language} Code: Wrap your code in a single Markdown code block, starting with the language specifier '{language_lower}'. "
        "2. Explanation: On a new line, write 'EXPLANATION: ' followed by a brief, high-level overview of the code (2-3 sentences). "
        "3. Time Complexity: On a new line, write 'TIME_COMPLEXITY: ' followed by the Big O notation (e.g., O(N^2)). "
        "4. Space Complexity: On a new line, write 'SPACE_COMPLEXITY: ' followed by the Big O notation (e.g., O(1)). "
        "DO NOT include any other text, pre-amble, or markdown formatting outside of the code block and the three tagged lines."
    )
    
    full_prompt = f"Generate a single, complete {language} script for the request: {prompt}"

    try:
        response = client.models.generate_content(
            model=CODE_MODEL,
            contents=full_prompt,
            config={"system_instruction": system_instruction}
        )
        
        raw_text = response.text
        
        # 2. Parsing the single response text into four outputs
        
        # Regex to find the code block (permissive for various language specifiers)
        code_match = re.search(r'```[a-zA-Z\#\+]*\n(.*?)```', raw_text, re.DOTALL)
        code = code_match.group(0) if code_match else raw_text
        
        # Regex to find explanation
        explanation_match = re.search(r'EXPLANATION:\s*(.*)', raw_text)
        explanation = explanation_match.group(1).strip() if explanation_match else "N/A (Parsing Error)"
        
        # Regex to find time complexity
        time_match = re.search(r'TIME_COMPLEXITY:\s*(.*)', raw_text)
        time_complexity = time_match.group(1).strip() if time_match else "N/A (Parsing Error)"
        
        # Regex to find space complexity
        space_match = re.search(r'SPACE_COMPLEXITY:\s*(.*)', raw_text)
        space_complexity = space_match.group(1).strip() if space_match else "N/A (Parsing Error)"
        
        return code, time_complexity, space_complexity, explanation
            
    except APIError as e:
        error_msg = f"Gemini API Error: An error occurred while generating code: {e}"
        return error_msg, "N/A", "N/A", error_msg
    except Exception as e:
        error_msg = f"An unexpected error occurred: {e}"
        return error_msg, "N/A", "N/A", error_msg


# ----------------------------------------------------------------------
## Gradio Interface Setup
# ----------------------------------------------------------------------

with gr.Blocks(title=TITLE, css=custom_css) as demo:
    gr.Markdown(f"## {TITLE}")
    gr.Markdown(DESCRIPTION)
    
    # Input section
    with gr.Row():
        prompt_input = gr.Textbox(
            label="Code Request",
            placeholder="e.g., 'A function to implement binary search on a sorted list.'",
            lines=3,
            scale=3 
        )
        language_input = gr.Dropdown(
            label="Language",
            choices=SUPPORTED_LANGUAGES,
            value="Python", 
            interactive=True,
            scale=1
        )
    
    # Button to trigger the generation and analysis
    generate_button = gr.Button("Generate & Analyze 🧠", variant="primary")
    
    # Main Output section (Code and Analysis)
    with gr.Row():
        # Partition 1: Generated Code (Larger Column)
        with gr.Column(scale=2, min_width=300):
            code_output = gr.Code(
                label="Generated Code", 
                interactive=False, 
                lines=20
            )
        
        # Partition 2: Analysis & Explanation (Smaller Column)
        with gr.Column(scale=1, min_width=150):
            # Explanation Partition
            explanation_output = gr.Textbox(
                label="Explanation",
                interactive=False,
                lines=5,
                max_lines=5,
                show_copy_button=True
            )
            
            # Complexity Partition
            gr.Markdown("### 📊 Complexity Analysis")
            
            time_output = gr.Textbox(
                label="Time Complexity", 
                interactive=False,
                lines=1,
                max_lines=1
            )
            
            space_output = gr.Textbox(
                label="Space Complexity", 
                interactive=False,
                lines=1,
                max_lines=1
            )
            
    # Wire up the generation button
    generate_button.click(
        fn=generate_code_and_analyze,
        inputs=[prompt_input, language_input], 
        outputs=[code_output, time_output, space_output, explanation_output] 
    )
    
    # Optional: Add some example prompts
    gr.Examples(
        examples=[
            ["A function to perform a bubble sort on an array.", "C++"],
            ["A function to check if a string is a palindrome.", "Python"],
            ["Write a script that calculates the sum of numbers from 1 to 10 and prints the result.", "Python"]
        ],
        inputs=[prompt_input, language_input] 
    )

# Launch the Gradio app
if __name__ == "__main__":
    if not client:
        print("\n*** WARNING ***")
        print("The Gemini API Client could not be initialized. Please set the GEMINI_API_KEY environment variable.")
        print("You can still view the interface, but code generation will not work.")
        print("***************\n")
        
    demo.launch()
