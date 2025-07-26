# 🧠 Complete Setup & Usage Guide: Ollama + Phi 3.5 on macOS with Python Integration

This guide provides a complete walkthrough to install, run, and integrate the **Phi 3.5** language model using **Ollama** on **macOS**, with optional **Python API access**.

---

## ✅ Prerequisites

- macOS (Apple Silicon M1/M2/M3 or Intel CPU)  
- Homebrew installed → [https://brew.sh/](https://brew.sh/)  
- Python 3.x with `requests` module  

Install Python package if not already installed:

```bash
pip install requests
```

---

## ⚙️ Step 1: Install Ollama CLI & Server

Install via Homebrew:

```bash
brew install ollama
```

Verify the installation:

```bash
ollama --version
```

---

## 🔁 Step 2: Start Ollama as a Background Service

```bash
brew services start ollama
```

This ensures Ollama starts at login and runs in the background.

---

## 📥 Step 3: Pull the Phi 3.5 Language Model

```bash
ollama pull phi3.5
```

This downloads the model locally.

---

## 🚀 Step 4: Run the Phi 3.5 Model

```bash
ollama run phi3.5:latest
```

You can now interact with the model via the terminal.

---

## 🛑 Step 5: Stop the Ollama Server

```bash
brew services stop ollama
```

---

## 🧪 Step 6: Python Integration – Call Phi 3.5 from Code

Ollama serves a local API on `http://localhost:11434`. Here's how to query it using Python:

```python
import requests

def query_phi35(prompt):
    response = requests.post(
        'http://localhost:11434/api/generate',
        json={
            'model': 'phi3.5',
            'prompt': prompt,
            'stream': False
        }
    )
    return response.json()['response']

# Example usage
print(query_phi35("What is the capital of France?"))
```

---

## 🧼 Extra: Clean Up or Remove Ollama (Optional)

To uninstall Ollama:

```bash
brew uninstall ollama
```

To remove models and config:

```bash
rm -rf ~/.ollama
```

---

## 📌 Notes

- Ollama listens on `localhost:11434`
- Models are cached in `~/.ollama/models`
- You can use `ollama list` to view all downloaded models
- For more: [https://ollama.com](https://ollama.com)

---

Happy hacking! 🧑‍💻🧪
