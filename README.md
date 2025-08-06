# Medical Diagnosis RAG System

A comprehensive Flask-based backend API for medical diagnosis using Retrieval-Augmented Generation (RAG) with Pinecone vector database and Google Gemini AI.

## Features

- 🤖 **AI-Powered Medical Assistant**: Uses Google Gemini 2.0 Flash for intelligent responses
- 📚 **Document Processing**: Automatically processes and chunks medical PDF documents
- 🔍 **Vector Search**: Pinecone vector database for efficient document retrieval
- 🏥 **Medical Focus**: Specialized prompts for medical information and guidance
- 🌐 **RESTful API**: Complete Flask API with multiple endpoints
- 💬 **Chat Interface**: Beautiful web-based chat interface
- 🔒 **Safety First**: Includes medical disclaimers and safety warnings
### Results
<img width="1236" height="914" alt="image" src="https://github.com/user-attachments/assets/ac07cd4f-9466-42f2-8671-0fe27aafbe49" />

## Architecture

```
medical_diagnosis_RAG/

│   ├── app.py                 # Main Flask application
|   |--/notebooks
│   ├── data/
│   │   └── medical1.pdf       # Medical documents
│   ├── src/
│   │   ├── /chat     # PDF processing and text splitting
│   │   ├──/config     # Vector store initialization
│   │   └──/indexing        # Medical-specific prompts
│   └── templates/
│       └── chat.html          # Web chat interface
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## Prerequisites

- Python 3.8+
- Pinecone account and API key
- Google AI Studio API key
- Medical PDF documents

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd medical_diagnosis_RAG
   ```

2. **Install dependencies**
   ```bash 
   uv init
   ```
   ```bash
   uv venv
   ```
   ```bash
   .venv\\Scripts\\activate
   ```

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the backend directory:
   ```env
   PINECONE_API_KEY=your_pinecone_api_key_here
   GOOGLE_API_KEY=your_google_ai_api_key_here
   ```

4. **Add medical documents**
   Place your medical PDF files in the `data/` directory.

## Usage

### Starting the Server

```bash
cd backend
python app.py
```

The server will start on `http://localhost:5000`

### API Endpoints

#### 1. Health Check
```http
GET /api/health
```
Returns the health status of the API and its components.

#### 2. Chat Interface
```http
GET /
```
Serves the web-based chat interface.


## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `PINECONE_API_KEY` | Your Pinecone API key | Yes |
| `GOOGLE_API_KEY` | Your Google AI Studio API key | Yes |


### Pinecone Setup

1. Create a Pinecone account at [pinecone.io](https://pinecone.io)
2. Create an index named `medical-rag`
3. Set the dimension to `784` 
4. Copy your API key to the `.env` file

### Google AI Studio Setup

1. Visit [Google AI Studio](https://aistudio.google.com)
2. Create an API key
3. Copy the key to the `.env` file

## Customization


### Modifying Prompts

Edit `/src/config/config.py` to customize the medical assistant's behavior and responses.


## Safety and Disclaimers

⚠️ **Important Medical Disclaimer**

This system is designed for educational and informational purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns.




- **Embedding Model**: HuggingFace BioBERT
- **Vector Search**: Pinecone for scalable similarity search
- **Text Chunking**: 2000 characters with 200 character overlap
- **Retrieval**: Top 10 most relevant documents per query


**Remember**: This is an educational tool. Always consult healthcare professionals for medical advice.
