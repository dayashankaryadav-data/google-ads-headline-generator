import re

import gradio as gr
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate

# Reads OPENAI_API_KEY from the .env file
load_dotenv()

# Google Ads allows up to 30 characters per headline
MAX_CHARS = 30

prompt_template_str = """
You write Google Ads headlines for non-profit organisations.

Write 5 headlines for this programme or event: {programme}

Rules:
1. Each headline must be 25 characters or fewer, including spaces
2. Use clear, friendly language with a reason to click
3. Do not invent facts such as dates, prices or numbers
4. Return only a numbered list of 5 headlines
"""

prompt_template = PromptTemplate.from_template(prompt_template_str)


def check_lengths(text):
    """Add the character count to each headline and flag any that are too long."""
    results = []
    for line in text.splitlines():
        # Remove the list number, for example "1. "
        headline = re.sub(r"^\s*\d+[.)]\s+", "", line).strip()
        if not headline:
            continue
        length = len(headline)
        status = "OK" if length <= MAX_CHARS else "TOO LONG"
        results.append(f"{len(results) + 1}. {headline} ({length} characters, {status})")
    return "\n".join(results)


def generate_headlines(programme):
    if not programme.strip():
        return "Please enter a programme or event."
    model = init_chat_model("gpt-6-luna", model_provider="openai")
    prompt = prompt_template.format(programme=programme)
    response = model.invoke(prompt)
    return check_lengths(response.text)


demo = gr.Interface(
    fn=generate_headlines,
    inputs=[gr.Textbox(label="Programme or Event", lines=1)],
    outputs=[gr.Textbox(label="Headlines", lines=5)],
    flagging_mode="never",
    title="Google Ads Headline Generator",
    description="Enter a non-profit programme or event to get 5 short ad headlines",
)

if __name__ == "__main__":
    demo.launch()
