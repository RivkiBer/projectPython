import requests
import os
import platform
import subprocess
import random


def open_image(file_path):
    """פונקציית עזר לפתיחת תמונה בחלון קופץ"""
    if not os.path.exists(file_path):
        print(f"❌ שגיאה: התמונה {file_path} לא נמצאה.")
        return

    try:
        if platform.system() == 'Windows':
            os.startfile(file_path)
        elif platform.system() == 'Darwin':  # macOS
            subprocess.call(('open', file_path))
        else:  # Linux
            subprocess.call(('xdg-open', file_path))
        print(f"✅ התמונה {file_path} נפתחה בהצלחה!")
    except Exception as e:
        print(f"❌ שגיאה בפתיחת התמונה: {e}")


def create_mock_files(num_files=15):
    """
    יוצרת קבצי פייתון זמניים עם פונקציות באורכים אקראיים.
    מחזירה רשימה של שמות הקבצים שנוצרו.
    """
    generated_files = []
    print(f"🛠️ מייצר {num_files} קבצי בדיקה עם פונקציות באורכים שונים...")

    for i in range(num_files):
        filename = f"dummy_test_file_{i}.py"
        with open(filename, "w", encoding="utf-8") as f:
            # כל קובץ יקבל בין 3 ל-10 פונקציות
            num_functions = random.randint(3, 10)

            for j in range(num_functions):
                # אורך הפונקציה יהיה אקראי: בין 2 שורות ל-35 שורות (כדי לייצר שגיאות)
                func_length = random.randint(2, 35)
                f.write(f"def random_function_{i}_{j}():\n")

                # מוסיפים docstring לחלק מהפונקציות, ולחלק לא (כדי לייצר שגיאות Missing Docstring)
                if random.choice([True, False]):
                    f.write('    """זהו תיעוד לדוגמה"""\n')

                # כתיבת תוכן הפונקציה
                for k in range(func_length):
                    f.write(f"    x_{k} = {k} # סתם שורת קוד\n")

                f.write("\n\n")

        generated_files.append(filename)

    return generated_files


def test_analyze_endpoint():
    url = "http://127.0.0.1:8000/analyze"

    # 1. יצירת כמות גדולה של קבצים
    test_filenames = create_mock_files(num_files=10)  # אפשר לשנות את המספר כאן

    print("🚀 שולח את כל הקבצים לשרת במכה אחת...")

    # 2. הכנת הקבצים לשליחה בבקשת POST אחת
    multipart_form_data = []
    file_objects = []  # נשמור את האובייקטים כדי שנוכל לסגור אותם בסוף

    try:
        for filename in test_filenames:
            f = open(filename, "rb")
            file_objects.append(f)
            # הפורמט שFastAPI מצפה לו לקבלת רשימת קבצים
            multipart_form_data.append(("files", (filename, f, "text/x-python")))

        # 3. שליחת הבקשה
        response = requests.post(url, files=multipart_form_data)

        # 4. בדיקת התשובה
        if response.status_code == 200:
            data = response.json()
            print("\n✅ התקבלה תשובה תקינה מהשרת!")
            print(f"📊 סיכום הניתוח: {data.get('summary')}")

            # 5. פתיחת הגרפים
            graphs = data.get("graphs", {})
            if graphs:
                print("\n🖼️ פותח את הגרפים שהתקבלו...")
                for graph_name, graph_path in graphs.items():
                    open_image(graph_path)
            else:
                print("⚠️ לא נמצאו גרפים בתשובת השרת.")
        else:
            print(f"❌ השרת החזיר שגיאה: {response.status_code}")
            print(response.text)

    except requests.exceptions.ConnectionError:
        print("❌ שגיאת התחברות: האם השרת פועל ברקע? (uvicorn server:app --reload)")

    finally:
        # ניקוי: סגירת הקבצים הפתוחים בזיכרון
        for f in file_objects:
            f.close()

        # מחיקת כל קבצי הבדיקה הזמניים מהכונן
        print("\n🧹 מנקה קבצים זמניים...")
        for filename in test_filenames:
            if os.path.exists(filename):
                os.remove(filename)


if __name__ == "__main__":
    test_analyze_endpoint()