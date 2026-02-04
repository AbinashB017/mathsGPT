# MathsGPT - Text to Math Problem Solver

A Streamlit application that solves math problems and answers questions using AI powered by Groq's LLMs.

## Features

- **Math Problem Solver**: Solves mathematical problems step-by-step
- **Wikipedia Search**: Searches for information on various topics
- **Chat Interface**: Interactive chat-based interface for asking questions
- **Fast Processing**: Powered by Groq's fast language models

## Prerequisites

- Python 3.10+
- Groq API Key (get one at [console.groq.com](https://console.groq.com))

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/8-MathsGPT.git
cd 8-MathsGPT/8-MathsGPT
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your API keys:
```
GROQ_API_KEY=your_groq_api_key_here
OPENAI_API_KEY=your_openai_api_key_here (optional)
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser and navigate to `http://localhost:8501`

3. Enter your Groq API key in the sidebar

4. Ask your math question and click "Find my answer"

## Technologies Used

- **Streamlit**: Web application framework
- **LangChain**: LLM orchestration framework
- **Groq**: Fast language model inference
- **Python**: Core language

## Models Used

- `llama-3.1-8b-instant`: Fast and efficient language model

## License

MIT License

## Contributing

Feel free to open issues and submit pull requests.
