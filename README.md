# RAGChatbot

## Project Overview

This repository contains a RAG (Retrieval-Augmented Generation) chatbot implemented in Python. It leverages Langchain and Groq AI to provide conversational responses based on provided documents. The application uses PDF documents as its knowledge base, allowing users to query and receive information extracted from these documents.

## Key Features & Benefits

-   **Document-Based Chat:** Chat with an AI that uses your PDF documents as its knowledge source.
-   **Langchain Integration:** Leverages the powerful Langchain library for building sophisticated language applications.
-   **Groq AI Integration:** Uses Groq AI for efficient and cost-effective language processing.
-   **Streamlit Interface:**  User-friendly interface built with Streamlit for easy interaction.
-   **Vector Database:** Employs Chroma for efficient storage and retrieval of document embeddings.
-   **Hugging Face Embeddings:** Utilizes Hugging Face embeddings for high-quality semantic representation of text.

## Prerequisites & Dependencies

Before you begin, ensure you have the following installed:

-   **Python:**  Version 3.7 or higher.
-   **Pip:** Python package installer.

You'll also need to install the required Python packages:

```bash
pip install streamlit python-dotenv langchain langchain-groq pypdf langchain-text-splitters chromadb langchain-community huggingface_hub
```

## Installation & Setup Instructions

1.  **Clone the Repository:**

    ```bash
    git clone https://github.com/codezshubham/RAGChatbot.git
    cd RAGChatbot
    ```

2.  **Install Dependencies:**

    ```bash
    pip install -r requirements.txt  # Create requirements.txt if not present and add dependencies mentioned above
    ```

3.  **Set up Environment Variables:**

    Create a `.env` file in the project root directory and add your Groq API key:

    ```
    GROQ_API_KEY=YOUR_GROQ_API_KEY
    ```

    You can obtain a Groq API key from [GroqCloud](https://console.groq.com).  Make sure to load environment variables using the `dotenv` package, as shown in `app.py`.

4.  **Run the Streamlit Application:**

    ```bash
    streamlit run app.py
    ```

    This will open the application in your web browser.

## Usage Examples

1.  **Upload a PDF Document:**

    Use the Streamlit file uploader to upload a PDF document.

2.  **Ask Questions:**

    Type your questions in the text input field and press Enter. The chatbot will provide answers based on the content of the uploaded PDF document.

Here's a basic example of how to load and process a PDF document within the `app.py` script:

```python
from langchain_community.document_loaders import PyPDFLoader

# Load PDF
loader = PyPDFLoader("path/to/your/document.pdf")
documents = loader.load()

# Example: Print the first document
print(documents[0].page_content)
```

## Configuration Options

-   **Groq API Key:**  Set the `GROQ_API_KEY` environment variable to authenticate with the Groq API.
-   **Text Splitting Parameters:** Adjust the `chunk_size` and `chunk_overlap` parameters in `RecursiveCharacterTextSplitter` to optimize text splitting for your documents.
-   **Embedding Model:**  You can change the `HuggingFaceEmbeddings` model used for embeddings.  Experiment with different models to improve performance.

## Contributing Guidelines

Contributions are welcome! Here's how you can contribute:

1.  **Fork the Repository:**

    Fork the repository to your own GitHub account.

2.  **Create a Branch:**

    Create a new branch for your feature or bug fix:

    ```bash
    git checkout -b feature/your-feature-name
    ```

3.  **Make Changes:**

    Implement your changes and ensure they are well-tested.

4.  **Commit Changes:**

    Commit your changes with a descriptive commit message:

    ```bash
    git commit -m "Add: Your descriptive commit message"
    ```

5.  **Push to Branch:**

    Push your branch to your forked repository:

    ```bash
    git push origin feature/your-feature-name
    ```

6.  **Create a Pull Request:**

    Submit a pull request to the main repository.  Provide a clear description of your changes and their purpose.

## License Information

This project has no license specified. All rights are reserved by the owner.

## Acknowledgments

-   This project utilizes the Langchain library, the Groq API, the Streamlit framework, the Chroma vector database, and Hugging Face embeddings.
-   Special thanks to the developers and maintainers of these libraries and services.
