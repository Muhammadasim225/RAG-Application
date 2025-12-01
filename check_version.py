try:
    import langchain
    print(f"VERSION:{langchain.__version__}")
except ImportError:
    print("VERSION:NOT_INSTALLED")
except Exception as e:
    print(f"ERROR:{e}")
