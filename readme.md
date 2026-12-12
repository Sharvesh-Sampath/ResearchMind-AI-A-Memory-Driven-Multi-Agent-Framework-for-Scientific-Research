python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
second terminal 
 cd "$HOME\OneDrive\Desktop\project1"
 .\venv\Scripts\Activate.ps1
python -m streamlit run app.py