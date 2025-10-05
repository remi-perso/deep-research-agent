import certifi
import os
os.environ['SSL_CERT_FILE'] = certifi.where()

import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager

load_dotenv(override=True)


async def run(query: str):
    """Run the deep research process and yield updates"""
    try:
        async for chunk in ResearchManager().run(query):
            yield chunk
    except Exception as e:
        yield f"Error: {str(e)}"


# Create the Gradio interface
with gr.Blocks(
    theme=gr.themes.Default(primary_hue="sky"),
    title="Deep Research Agent",
    description="AI-powered research assistant that performs comprehensive web research and delivers detailed reports"
) as ui:
    
    gr.Markdown("""
    # 🔍 Deep Research Agent
    
    Enter any research query below and get a comprehensive report delivered to your email!
    
    **How it works:**
    1. 🧠 AI plans strategic searches
    2. 🔎 Performs multiple web searches in parallel  
    3. 📝 Synthesizes findings into detailed reports
    4. 📧 Delivers results via email
    
    **Example queries:**
    - "Latest AI frameworks in 2025"
    - "Competitive analysis of electric vehicle market" 
    - "Best practices for remote team management"
    """)
    
    with gr.Row():
        with gr.Column(scale=4):
            query_textbox = gr.Textbox(
                label="Research Query",
                placeholder="What would you like to research?",
                lines=3
            )
        with gr.Column(scale=1):
            run_button = gr.Button("🚀 Run Research", variant="primary", size="lg")
    
    report = gr.Markdown(
        label="Research Progress & Results",
        value="Enter a query above to start your research..."
    )
    
    # Event handlers
    run_button.click(fn=run, inputs=query_textbox, outputs=report)
    query_textbox.submit(fn=run, inputs=query_textbox, outputs=report)


if __name__ == "__main__":
    ui.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
