import subprocess
import sys
import time
import os

def start_services():
    print("Starting FastAPI (Backend & Driver UI) on port 8000...")
    fastapi_process = subprocess.Popen([sys.executable, "-m", "uvicorn", "main:app", "--port", "8000"])
    
    time.sleep(2) # Wait for FastAPI to bind
    
    print("Starting Streamlit (Company Dashboard) on port 8501...")
    streamlit_process = subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app.py"])
    
    try:
        fastapi_process.wait()
        streamlit_process.wait()
    except KeyboardInterrupt:
        print("\nShutting down services...")
        fastapi_process.terminate()
        streamlit_process.terminate()
        fastapi_process.wait()
        streamlit_process.wait()
        print("Shutdown complete.")

if __name__ == "__main__":
    start_services()
