# 🤖 Sentiment Analysis Web App

An interactive web application built with Gradio and powered by a Hugging Face Transformers model to perform real-time sentiment analysis. This project is containerized with Docker and automatically deployed on Hugging Face Spaces via GitHub.

**Live Demo:** [Link to your Hugging Face Space will go here]

---

## ✨ Features

-   **Real-time Analysis:** Get instant sentiment predictions (Positive, Negative, or Neutral).
-   **Score Visualization:** A dynamic bar plot shows the model's confidence for each label.
-   **Interactive UI:** A polished and responsive interface built with Gradio.
-   **CI/CD Pipeline:** Automatically updates on `git push` to the main branch.

## 🛠️ Tech Stack

-   **Model:** `distilbert-base-uncased-finetuned-sst-2-english`
-   **Frameworks:** Gradio, Transformers
-   **Containerization:** Docker
-   **Version Control:** Git & GitHub
-   **Deployment:** Hugging Face Spaces

## 🚀 How to Run Locally

1.  **Clone the repository:**
    ```bash
    git clone [Your-GitHub-Repo-URL]
    cd [Your-Repo-Name]
    ```
2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run the application:**
    ```bash
    gradio app.py
    ```