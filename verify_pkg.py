import sys
print(f"Python executable: {sys.executable}")
try:
    import langchain
    print(f"langchain version: {langchain.__version__}")
    print(f"langchain path: {langchain.__file__}")
    import langchain.chains
    print("langchain.chains imported successfully")
except ImportError as e:
    print(f"Import failed: {e}")
except Exception as e:
    print(f"Error: {e}")
