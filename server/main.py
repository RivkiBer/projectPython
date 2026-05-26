import json
# ייבוא הפונקציה (או המחלקה) שיצרנו בקובץ analyzer.py
from analyzer import analyze_project_efficiently


def main():
    # 1. הגדר את הנתיב המלא לתיקייה שאתה רוצה לבדוק
    # (השתמש בקידומת 'r' לפני המחרוזת כדי שפייתון יתעלם מלוכסנים הפוכים בווינדוס)
    target_directory = r"C:\שנה ב תכנות\webapi\פרויקט מורחב\projectPython\wit\wit.py"

    print(f"🚀 מתחיל סריקה של התיקייה: {target_directory}")

    # 2. קריאה לפונקציית הניתוח היעילה והעברת הנתיב
    try:
        issues = analyze_project_efficiently(target_directory)

        # 3. הצגת התוצאות
        print(f"✅ הסריקה הסתיימה בהצלחה! נמצאו סך הכל {len(issues)} בעיות/אזהרות.")

        # הדפסת הרשימה בצורה קריאה ויפה (Pretty Print) עם אינדנטציה
        print(json.dumps(issues, indent=4, ensure_ascii=False))

    except Exception as e:
        print(f"❌ שגיאה במהלך הסריקה: {e}")


# נקודת הכניסה התקנית של סקריפט בפייתון
if __name__ == "__main__":
    main()