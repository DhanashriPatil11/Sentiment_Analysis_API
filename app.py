 
# app.py
import gradio as gr
from transformers import pipeline

# --- 1. Load Model and Define Core Function ---

# Load the sentiment analysis pipeline from Hugging Face
# This is loaded once when the app starts, making it efficient.
pipe = pipeline(model="distilbert/distilbert-base-uncased-finetuned-sst-2-english")

def analyze_sentiment(text):
    """
    This function takes text as input, passes it to the model,
    and returns a dictionary of labels and their scores, formatted for Gradio.
    """
    if not text: # Handle empty input
        return {}
    results = pipe(text)
    # The gr.Label component expects a dictionary of {label: score}
    return {result['label']: result['score'] for result in results}

# --- 2. Create the Gradio UI with Blocks and a Theme ---

# Custom CSS for more granular control over styling
custom_css = """
body {
    background-color: #f0f4f7; /* A light, clean background color */
}
.gradio-container {
    border-radius: 15px !important;
}
.gr-button {
    background-color: #4A90E2 !important; /* A modern blue for buttons */
    color: white;
    font-weight: bold;
}
"""

# The gr.Blocks class allows for more complex, custom layouts
with gr.Blocks(theme=gr.themes.Glass(), css=custom_css) as demo:
    # Title and Introduction using Markdown
    gr.Markdown(
        """
        # 🤖 Advanced Sentiment Analysis
        ### Analyze text sentiment with DistilBERT and Hugging Face
        Enter a sentence and see the predicted sentiment. The model will classify the text as **POSITIVE** or **NEGATIVE** and provide a confidence score.
        """
    )
    
    # Main layout with a two-column structure
    with gr.Row():
        with gr.Column(scale=2):
            # Input Textbox
            text_input = gr.Textbox(
                placeholder="e.g., 'This movie was absolutely fantastic!'",
                lines=5,
                label="Your Text",
                info="Type or paste the text you want to analyze."
            )
            # Submit Button
            submit_btn = gr.Button("Analyze Sentiment", variant="primary")
        
        with gr.Column(scale=1):
            # Output Label for classification results
            output_label = gr.Label(
                num_top_classes=2,
                label="Prediction Results"
            )

    # Accordion for "Learn More About the Model" section
    with gr.Accordion("Learn More About the Model", open=False):
        gr.Markdown(
            """
            This demo uses `distilbert-base-uncased-finetuned-sst-2-english`, a model from Hugging Face that has been fine-tuned on a sentiment analysis task. 
            - **DistilBERT** is a smaller, faster, and lighter version of the BERT model.
            - It's perfect for applications where speed and efficiency are important.
            - The output shows the model's confidence in its prediction for each label.
            """
        )

    # Pre-defined examples for users to try
    gr.Examples(
        examples=[
            "This is a fantastic and innovative product! Highly recommended.",
            "I am incredibly disappointed with the quality and the customer service.",
            "It's an okay movie, not great but not terrible either.",
            "The event was well-organized and the speakers were insightful."
        ],
        inputs=text_input,
        outputs=output_label,
        fn=analyze_sentiment
    )
    
    # Link the button click to the prediction function
    submit_btn.click(
        fn=analyze_sentiment,
        inputs=text_input,
        outputs=output_label
    )

# --- 3. Launch the App ---
if __name__ == "__main__":
    demo.launch(share=True)