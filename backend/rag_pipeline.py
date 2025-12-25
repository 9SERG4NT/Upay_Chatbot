import os
import firebase_admin
from firebase_admin import credentials, firestore
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.schema import Document
from langchain.text_splitter import CharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

# Global variables
db = None
vector_store = None
qa_chain = None

def initialize_firebase():
    global db
    if not firebase_admin._apps:
        cred_path = "serviceAccountKey.json"
        if os.path.exists(cred_path):
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred)
            db = firestore.client()
            print("Firebase initialized.")
        else:
            print("Warning: serviceAccountKey.json not found. Using mock data mode.")
            db = None
    else:
        db = firestore.client()

def fetch_student_data():
    if db:
        students_ref = db.collection("students")
        docs = students_ref.stream()
        students = []
        for doc in docs:
            students.append(doc.to_dict())
        return students
    else:
        # Return mock data if Firebase is not connected
        from seed_data import generate_student_data
        return generate_student_data()

def create_documents(students):
    documents = []
    for student in students:
        # Create a text representation of the student record
        content = (
            f"Student Name: {student.get('name')}\n"
            f"Age: {student.get('age')}\n"
            f"Grade: {student.get('grade')}\n"
            f"Attendance: {student.get('attendance')}%\n"
            f"Performance: {student.get('performance')}\n"
            f"Remarks: {student.get('remarks')}\n"
        )
        documents.append(Document(page_content=content, metadata={"source": "firestore"}))
    return documents

def initialize_rag_pipeline():
    global vector_store, qa_chain
    
    # 1. Fetch Data
    students = fetch_student_data()
    documents = create_documents(students)
    
    if not documents:
        print("No documents to index.")
        return

    # 2. Split Text (Optional for small records, but good practice)
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
    texts = text_splitter.split_documents(documents)

    # 3. Embeddings
    # Check which API key is available
    if os.getenv("GOOGLE_API_KEY"):
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        llm = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0)
    elif os.getenv("OPENAI_API_KEY"):
        embeddings = OpenAIEmbeddings()
        llm = ChatOpenAI(temperature=0)
    else:
        raise ValueError("Please set GOOGLE_API_KEY or OPENAI_API_KEY in .env")

    # 4. Vector Store
    # Persist directory for Chroma
    persist_directory = "chroma_db"
    vector_store = Chroma.from_documents(
        documents=texts, 
        embedding=embeddings,
        persist_directory=persist_directory
    )
    
    # 5. Retrieval Chain
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm, 
        chain_type="stuff", 
        retriever=retriever,
        return_source_documents=True
    )
    print("RAG Pipeline initialized successfully.")

def query_rag(query_text):
    if not qa_chain:
        initialize_rag_pipeline()
    
    if not qa_chain:
         return {"result": "Error: RAG pipeline could not be initialized.", "source_documents": []}

    result = qa_chain.invoke({"query": query_text})
    return result
