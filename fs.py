from dotenv import load_dotenv
from openai import OpenAI
import requests
import os
import pypdf
from typing import List

from langchain_openai import ChatOpenAI  # Updated import
from langchain_core.prompts import PromptTemplate
from langchain.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

def download_pdf(url: str, output_path: str) -> bool:
    """Download a PDF file from a URL."""
    try:
        response = requests.get(url)
        response.raise_for_status()
        with open(output_path, 'wb') as f:
            f.write(response.content)
        print(f"File downloaded successfully to {output_path}")
        return True
    except Exception as e:
        print(f"Failed to download file: {str(e)}")
        return False

def summarize_pdf(file_path: str, llm) -> str:
    """Load and summarize a PDF file."""
    try:
        document_loader = PyPDFLoader(file_path=file_path)
        documents = document_loader.load()
        summarize_chain = load_summarize_chain(llm)
        summary = summarize_chain.invoke({"input_documents": documents})  # Updated to use invoke
        return summary['output_text']
    except Exception as e:
        return f"Error summarizing PDF: {str(e)}"

def main():
    load_dotenv()
    
    # Configuration
    url = "https://www.cheat-sheets.org/saved-copy/The%20One%20Page%20Linux%20Manual.pdf"
    output_path = "linux_manual.pdf"
    
    # Initialize LLM
    llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
    
    # Download and summarize
    if download_pdf(url, output_path):
        summary = summarize_pdf(output_path, llm)
        print("\nSummary of the document:")
        print(summary)

if __name__ == "__main__":
    main()