# PDF Summarizer

This repository contains a web application that summarizes PDFs using different algorithms.
The application is built using FastAPI, a modern web framework for Python. The summarization algorithms
are from the [sumy](https://pypi.org/project/sumy/) library, which is a Python library for automatic summarization of documents and HTML pages.

The application provides a web interface to upload a PDF, select a summarization algorithm, and the number of sentences to include in the summary. The application then renders the summary in the browser.

## Running the application

To run the application, follow these steps:

1. Clone the repository to your local machine.
2. Install the required dependencies using pip: `pip install -r requirements.txt`
3. Run the application using: `uvicorn main:app --host 0.0.0.0 --port 8000`
4. Open your web browser and navigate to `http://localhost:8000/`
5. Upload a PDF, select a summarization algorithm, and the number of sentences to include in the summary.
6. The application will render the summary in the browser.

## Supported summarization algorithms

The application supports the following summarization algorithms:

* LexRank
* TextRank
* Latent Semantic Analysis (LSA)
* Luhn
