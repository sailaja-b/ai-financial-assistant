import os
#from openai import OpenAI


"""
#Real OpenAI API Code (locked for reference) 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_llm(question, context):
    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {"role": "system", "content": "Answer the question strictly using the provided context."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{question}"}
        ]
    )
    return response.output_text
"""


# Step 1: Load all text documents from the docs folder
def load_documents(folder):
    documents = []
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        with open(filepath, "r") as file:
            documents.append(file.read())
    return documents

# Step 2: Find which document might help answer the question
def find_context(question, documents):
    for doc in documents:
        # Check if any word from the question is in the document
        if any(word.lower() in doc.lower() for word in question.split()):
            return doc
    return ""  # If no relevant document found

# Step 3: Generate an answer (mocked for demo)
def get_answer(question, context):
    q = question.lower()
    if "loan" in q:
        return "Minimum income required for a loan is $50,000 per year. (Demo answer)"
    elif "early repayment" in q:
        return "Early repayment is allowed with no penalty. (Demo answer)"
    elif "advisors" in q:
        return "Advisors cannot give formal financial advice. (Demo answer)"
    else:
        # If question doesn't match keywords, show first 100 characters of context
        return f"Demo answer based on context: {context[:104]}"

# Step 4: Main program
def main():
    print("Welcome to AI Finance Knowledge Assistant!\n")
    
    # Load your documents
    documents = load_documents("docs")
    
    # Ask user for a question
    question = input("Ask a finance question: ")
    
    # Find relevant context
    context = find_context(question, documents)
    
    # Generate answer
    answer = get_answer(question, context)
    
    # Show answer
    print("\nAI Response:\n", answer)

# Run the program
if __name__ == "__main__":
    main()

