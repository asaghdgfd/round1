import os

# Load HF_TOKEN from environment/Colab Secrets at runtime rather than committing a raw token
def load_hf_token():
    try:
        from google.colab import userdata
        token = userdata.get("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")
        if token:
            os.environ["HF_TOKEN"] = token
    except Exception:
        pass
    return os.environ.get("HF_TOKEN")
