#!/usr/bin/env python3
import os
import sys
import subprocess
from pathlib import Path

def main():
    print("Medical Diagnosis RAG System")
    print("=" * 40)
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("Error: backend directory not found")
        sys.exit(1)
    
    app_file = backend_dir / "app.py"
    if not app_file.exists():
        print("Error: app.py not found in backend directory")
        sys.exit(1)
    
    data_dir = backend_dir / "data"
    if not data_dir.exists():
        print("Error: data directory not found in backend")
        sys.exit(1)
    
    pdf_files = list(data_dir.glob("*.pdf"))
    if not pdf_files:
        print("Warning: No PDF files found in backend/data/")
    
    env_file = Path("backend/.env")
    if not env_file.exists():
        print("Warning: .env file not found in backend directory")
        print("Please create .env file with:")
        print("PINECONE_API_KEY=your_pinecone_api_key")
        print("GOOGLE_API_KEY=your_google_ai_api_key")
        print("FLASK_DEBUG=True")
        print("PORT=5000")
    
    print("\nStarting the application...")
    print("Server will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("-" * 40)
    
    try:
        os.chdir("backend")
        subprocess.run([sys.executable, "app.py"], check=True)
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"\nError starting server: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 