import os
import requests
import json
from pathlib import Path

WIT_DIR = r'C:\Users\PC\Desktop\projectPython\wit'
SERVER_URL = 'http://127.0.0.1:8000'


def collect_python_files(directory):
    """
    אוספת את כל קבצי Python מהתיקייה
    """
    py_files = []
    for root, dirs, files in os.walk(directory):
        # דלג על תיקיות מיוחדות
        dirs[:] = [d for d in dirs if d not in ['.wit', '__pycache__', '.git']]

        for file in files:
            if file.endswith('.py'):
                py_files.append(os.path.join(root, file))
    return py_files


def push():
    """
    פונקציית push שמשדרת קבצים ל-FastAPI server לניתוח
    """
    print("\n🚀 מתחיל wit push...")

    # איסוף קבצים
    files = collect_python_files(WIT_DIR)

    if not files:
        print("⚠️ לא נמצאו קבצי Python לניתוח")
        return

    print(f"📁 נמצאו {len(files)} קבצים לניתוח")

    # הכנת קבצים להעברה
    files_payload = []
    for f in files:
        try:
            files_payload.append(('files', (os.path.basename(f), open(f, 'rb'), 'text/x-python')))
        except Exception as e:
            print(f"❌ שגיאה בפתיחת קובץ {f}: {e}")

    if not files_payload:
        print("❌ לא היה ניתן לטעון קבצים")
        return

    # שליחה ל-/alerts endpoint
    try:
        print("📊 שליחה לניתוח התראות...")
        response = requests.post(f'{SERVER_URL}/alerts', files=files_payload)

        if response.status_code == 200:
            alerts_data = response.json()
            print(f"✅ ניתוח התראות הסתיים!")
            print(f"📌 סך הכל בעיות: {alerts_data.get('total_issues', 0)}")

            if alerts_data.get('issues'):
                print("\n🔴 בעיות שנמצאו:")
                for issue in alerts_data['issues'][:10]:
                    print(f"  [{issue['file']}] {issue['type']}: {issue['msg']}")

                if len(alerts_data['issues']) > 10:
                    print(f"  ... ו{len(alerts_data['issues']) - 10} בעיות נוספות")
        else:
            print(f"❌ שגיאה מ-server: {response.status_code}")
            print(response.text)

    except requests.exceptions.ConnectionError:
        print("❌ שגיאה: לא ניתן להתחבר ל-FastAPI server")
        print("   ודא שה-server פועל: python -m uvicorn main:app --reload")
    except Exception as e:
        print(f"❌ שגיאה בשליחה: {e}")

    # סגירת כל הקבצים
    for _, (_, file_obj, _) in files_payload:
        try:
            file_obj.close()
        except:
            pass


if __name__ == '__main__':
    push()
