import gradio as gr
import requests
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

def generate_analogies(concept):
    if not concept.strip():
        return "❌ Please enter an engineering concept."
    
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    prompt = f"""Explain the engineering concept '{concept}' using three creative analogies:

1. Everyday life analogy (like traffic, cooking, sports):
2. Gaming or movie analogy:
3. Nature or biology analogy:

Keep each analogy short and clear (1-2 sentences each)."""
    
    data = {
        "model": "llama-3.3-70b-versatile",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 350,
        "temperature": 0.7
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 200:
            result = response.json()
            analogies = result["choices"][0]["message"]["content"]
            return analogies
        else:
            return f"⚠️ API Error: {response.status_code}"
    
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

# Create the web interface
with gr.Blocks(title="Engineering Metaphor Machine") as demo:
    gr.Markdown("# 🧠 Engineering Metaphor Machine")
    gr.Markdown("Enter any engineering concept and get **3 creative analogies** using LLM REST API")
    
    gr.Markdown("---")
    
    concept_input = gr.Textbox(
        label="📘 Engineering Concept",
        placeholder="e.g., recursion, semaphore, PID controller, linked list",
        lines=2
    )
    
    output_text = gr.Textbox(
        label="✨ Analogies Generated",
        lines=12,
        interactive=False
    )
    
    generate_btn = gr.Button("🚀 Generate Analogies", variant="primary")
    generate_btn.click(fn=generate_analogies, inputs=concept_input, outputs=output_text)
    
    gr.Markdown("---")
    gr.Markdown("### 💡 Example concepts to try:")
    gr.Markdown("- Deadlock\n- Capacitor charging\n- Big O notation\n- Virtual memory\n- Transistor")

# Launch the app
if __name__ == "__main__":
    demo.launch()