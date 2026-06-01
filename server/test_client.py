import os
import requests
import time

URL_BASE = "http://127.0.0.1:8000"


def create_dummy_files():
    """מייצרת קבצי פייתון פיקטיביים לצורך הבדיקות המגוונות"""
    print("📝 מייצר קבצי בדיקה זמניים...")

    # 1. קובץ מושלם ונקי באמת - כולל Docstrings כדי שלא יקפוץ סוג הבעיה Missing Docstring
    clean_code = """def add_numbers(a, b):
    \"\"\"Adds two numbers together and returns the result.\"\"\"
    return a + b

def greet(name):
    \"\"\"Returns a friendly greeting message for the user.\"\"\"
    return f"Hello, {name}"
"""
    with open("clean_code.py", "w", encoding="utf-8") as f:
        f.write(clean_code)

    # 2. קובץ "ספגטי" - פונקציה ארוכה מאוד ובעייתיות
    spaghetti_code = """import os
import sys

def my_massive_unorganized_function():
    print("Line 1")
    print("Line 2")
    print("Line 3")
    print("Line 4")
    print("Line 5")
    print("Line 6")
    print("Line 7")
    print("Line 8")
    print("Line 9")
    print("Line 10")
    print("Line 11")
    print("Line 12")
    print("Line 13")
    print("Line 14")
    print("Line 15")
    print("Line 16")
    print("Line 17")
    print("Line 18")
    print("Line 19")
    print("Line 20")
    import math # אימפורט באמצע פונקציה 
    return "Done"

def another_buggy_one():
    pass
"""
    with open("spaghetti_code.py", "w", encoding="utf-8") as f:
        f.write(spaghetti_code)


def clean_dummy_files():
    """מנקה את הקבצים הזמניים שנוצרו לצורך הטסט"""
    for fname in ["clean_code.py", "spaghetti_code.py"]:
        if os.path.exists(fname):
            os.remove(fname)
    print("\n🧹 קבצי הבדיקה הזמניים נוקו בהצלחה.")


def test_scenario_1_clean_code():
    """תרחיש 1: בדיקת קוד נקי לחלוטין (ניתוח מלא)"""
    print("\n" + "=" * 50)
    print("🚀 תרחיש 1: שליחת קוד נקי ל- /analyze")
    print("=" * 50)

    url = f"{URL_BASE}/analyze"
    with open("clean_code.py", "rb") as f:
        files = [("files", ("clean_code.py", f, "text/x-python"))]
        response = requests.post(url, files=files)

    if response.status_code == 200:
        res_json = response.json()
        print(f"📊 סטטוס תגובה: {res_json['status']}")
        print(f"📈 סיכום: {res_json['summary']}")
        print(f"⚠️ כמות בעיות שנמצאו: {res_json['summary']['total_issues']}")
        print(f"🖼️ גרפים שנוצרו: {res_json['graphs']}")
        print(
            "💡 שים לב: מכיוון שאין בעיות, גרף העוגה (Pie Chart) לא אמור להיווצר וזה תקין לחלוטין!"
        )
    else:
        print(f"❌ שגיאה בתקשורת עם השרת: {response.status_code}")


def test_scenario_2_messy_code():
    """תרחיש 2: בדיקת קוד בעייתי (ניתוח מלא עם גרפים ופתיחה אוטומטית)"""
    print("\n" + "=" * 50)
    print("🚀 תרחיש 2: שליחת קוד 'ספגטי' ל- /analyze (בדיקת גרפים ו-UUID)")
    print("=" * 50)

    url = f"{URL_BASE}/analyze"

    with open("clean_code.py", "rb") as f1, \
            open("spaghetti_code.py", "rb") as f2:

        files = [
            ("files", ("clean_code.py", f1, "text/x-python")),
            ("files", ("spaghetti_code.py", f2, "text/x-python")),
        ]

        response = requests.post(url, files=files)

    if response.status_code == 200:
        res_json = response.json()
        print(f"📊 סטטוס תגובה: {res_json['status']}")
        print(f"📈 סיכום הפרויקט: {res_json['summary']}")
        print(f"⚠️ כמות בעיות שנמצאו: {res_json['summary']['total_issues']}")

        print("\n🔍 פירוט הבעיות שנמצאו בקוד:")
        for issue in res_json["issues"]:
            file_key = issue.get('file_name') or issue.get('file') or issue.get('filename')
            print(f"  - קובץ: {file_key} | סוג: {issue.get('type')}")

        print("\n🖼️ נתיבי הגרפים הייחודיים שנוצרו ופתיחתם:")
        for graph_type, path in res_json["graphs"].items():
            if path:
                print(f"  🔹 {graph_type}: {path}")
                if os.path.exists(path):
                    print(f"     ✅ קובץ התמונה קיים! פותח על המסך...")
                    # פקודה לפתיחת הקובץ ישירות במציג התמונות של ווינדוס
                    os.startfile(path)
                    time.sleep(0.5)  # הפסקה קטנה כדי לתת לווינדוס זמן לפתוח בלי עומס
    else:
        print(f"❌ שגיאה בתקשורת עם השרת: {response.status_code}")


def test_scenario_3_fast_alerts():
    """תרחיש 3: בדיקה מהירה של התראות ללא הפקת גרפים"""
    print("\n" + "=" * 50)
    print("🚀 תרחיש 3: שליחת קבצים ל- /alerts (בדיקה מהירה ל-CLI ללא גרפים)")
    print("=" * 50)

    url = f"{URL_BASE}/alerts"
    with open("spaghetti_code.py", "rb") as f:
        files = [("files", ("spaghetti_code.py", f, "text/x-python"))]
        response = requests.post(url, files=files)

    if response.status_code == 200:
        res_json = response.json()
        print(f"📊 סטטוס תגובה: {res_json['status']}")
        print(f"🚨 סך הכל התראות חוסמות: {res_json['total_issues']}")
        print(f"📁 מפתח הגרפים קשרי (לא אמור להופיע): {'graphs' in res_json}")
    else:
        print(f"❌ שגיאה בתקשורת עם השרת: {response.status_code}")


if __name__ == "__main__":
    print("=== תחילת בדיקת קליינט מתקדמת ומגוונת ===")

    try:
        # 1. הכנת הסביבה
        create_dummy_files()

        # 2. הרצת התרחישים השונים
        test_scenario_1_clean_code()
        test_scenario_2_messy_code()
        test_scenario_3_fast_alerts()

    except Exception as e:
        print(f"❌ אירעה שגיאה במהלך הריצה: {e}")

    finally:
        # 3. ניקוי הקבצים שנוצרו
        clean_dummy_files()
        print("\n=== הבדיקה הסתיימה ===")