from flask import Flask, request, jsonify, render_template
from langchain_huggingface import HuggingFacePipeline
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.prompts import ChatPromptTemplate
from langchain.schema import Document

app = Flask(__name__, template_folder="templates")

# Hugging Face pipeline
llm = HuggingFacePipeline.from_model_id(
    model_id="google/flan-t5-small",
    task="text2text-generation",
    pipeline_kwargs={"max_new_tokens": 128},
)

# Context (Iron Lady FAQ info)
CONTEXT = """
Iron Lady offers leadership programs such as Leadership Development Program,
Women in Tech Mentorship, and Career Acceleration Bootcamp.
Durations vary: workshops (1-2 days), bootcamps (4-12 weeks), mentorships (3-6 months).
Many programs are online; some are offline in Bengaluru.
Certificates are provided on completion.
Mentors and coaches are industry women leaders and senior managers.
"""

# Prompt (using input_documents explicitly)
prompt = ChatPromptTemplate.from_template("""
You are an assistant that answers questions about Iron Lady leadership programs.

Context:
{input_documents}

Question: {question}

Answer:
""")

# Tell chain to expect input_documents instead of context
qa_chain = create_stuff_documents_chain(llm, prompt, document_variable_name="input_documents")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    q = data.get("message", "").strip()
    if not q:
        return jsonify({"answer": "Please type a question."}), 400

    try:
        doc = Document(page_content=CONTEXT)
        result = qa_chain.invoke({"input_documents": [doc], "question": q})
        return jsonify({"answer": result})
    except Exception as e:
        return jsonify({"answer": f"Sorry, something went wrong: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)
