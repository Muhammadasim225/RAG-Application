try:
    from langchain.chains.combine_documents import create_stuff_documents_chain
    print("Import successful")
except ImportError as e:
    print(f"Import failed: {e}")
