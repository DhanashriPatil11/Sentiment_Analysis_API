# api_test.py (with user input)
from gradio_client import Client

# Connect to your running Gradio app (do this once)
# CORRECT CODE
client = Client("http://127.0.0.1:7860/")
print("Connected to Gradio API client. Type 'quit' or 'exit' to stop.")

# Loop forever to keep asking for input
while True:
    # 1. Get a sentence from the user
    user_input = input("\nPlease enter a sentence to analyze: ")

    # 2. Check if the user wants to exit
    if user_input.lower() in ["quit", "exit"]:
        print("Exiting the client.")
        break

    # 3. Call the API with the user's sentence
    try:
        result = client.predict(
            text=user_input,
            api_name="/analyze_sentiment"
        )
        
        # 4. Unpack and print the results
        highlighted_text_output = result[0]
        barplot_output = result[1]

        print("\n--- Analysis Result ---")
        print("Verdict Data:", highlighted_text_output)
        print("Plot Data:", barplot_output)
        print("-----------------------")

    except Exception as e:
        print(f"An error occurred: {e}")