import langchain
import os
import sys

print(f"LangChain version: {langchain.__version__}")
print(f"LangChain file: {langchain.__file__}")
print(f"Path: {sys.path}")

try:
    from langchain.chains import RetrievalQA
    print("Successfully imported RetrievalQA")
except ImportError as e:
    print(f"Failed to import RetrievalQA: {e}")

try:
    import langchain.chains
    print(f"langchain.chains: {langchain.chains}")
    print(f"langchain.chains dir: {dir(langchain.chains)}")
except ImportError as e:
    print(f"Failed to import langchain.chains: {e}")
