from dotenv import load_dotenv
from openai import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

def main():
    load_dotenv()
    
    # Create prompt template
    prompt = PromptTemplate(
        template="Question: {question}\nAnswer:",
        input_variables=["question"]
    )

    # Initialize the language model
    llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
    
    # Create a chain using the new pipe syntax
    chain = prompt | llm
    
    # Use invoke instead of run
    response = chain.invoke({"question": "what is the meaning of life?"})
    print(response.content)

if __name__ == "__main__":
    main()