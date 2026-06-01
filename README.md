# CodeGuard - Code Analysis System

מערכת ניתוח קוד המשתלבת עם `wit push` כדי לבדוק את איכות הקוד והחזרת גרפים וסטטיסטיקות.

## 📋 תיאור המערכת

מערכת זו משתמשת ב:
- **Python** - שפת התכנות הראשית
- **FastAPI** - שרת backend
- **AST** - parsing וניתוח קוד Python
- **Matplotlib** - יצירת גרפים

## 🗂️ מבנה הפרויקט

```
projectPython/
├── wit/
│   ├── push.py           # קובץ push עם קישור ל-server
│   ├── wit.py            # ממשק wit עם הפונקציה push()
│   ├── add.py            # add command
│   ├── commit.py         # commit command
│   ├── status.py         # status command
│   ├── checkout.py       # checkout command
│   └── init.py           # init command
│
└── server/
    ├── main.py           # נקודת כניסה להפעלת ה-server
    ├── server.py         # FastAPI endpoints
    ├── analyzer.py       # ניתוח קוד AST
    └── graphes.py        # יצירת גרפים
```

## 🚀 הפעלה

### 1️⃣ התקנת Dependencies

```bash
pip install fastapi uvicorn matplotlib requests
```

### 2️⃣ הפעלת FastAPI Server

פתח terminal חדש וריץ:

```bash
cd C:\Users\PC\Desktop\projectPython\server
python -m uvicorn main:app --reload
```

או:

```bash
python main.py
```

צריך לראות:
```
🚀 מתחיל CodeGuard Server...
📡 Endpoint: http://127.0.0.1:8000
📊 Docs: http://127.0.0.1:8000/docs

INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

### 3️⃣ הפעלת wit push עם ניתוח

כשה-server פועל, בטרמינל שני:

```bash
cd C:\Users\PC\Desktop\projectPython\wit
python -c "from wit import push; push()"
```

או אם יש לך CLI:

```bash
python wit.py push
```

## 🔍 API Endpoints

### GET `/`
בדיקה שה-server פועל

```bash
curl http://127.0.0.1:8000/
```

### POST `/alerts`
קבלת התראות על בעיות בקוד

```bash
curl -X POST "http://127.0.0.1:8000/alerts" \
  -F "files=@file1.py" \
  -F "files=@file2.py"
```

Response:
```json
{
  "status": "success",
  "total_issues": 24,
  "issues": [
    {
      "file": "add.py",
      "type": "Missing Docstring",
      "msg": "לפונקציה 'add_file' חסר תיעוד"
    },
    ...
  ]
}
```

### POST `/analyze`
ניתוח מלא עם גרפים

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -F "files=@file1.py" \
  -F "files=@file2.py"
```

Response:
```json
{
  "status": "success",
  "summary": {
    "total_files": 2,
    "total_issues": 24,
    "total_functions": 19
  },
  "issues": [...],
  "graphs": [
    "histogram.png",
    "pie_chart.png",
    "bar_chart.png"
  ]
}
```

## 📊 בדיקות הקוד

המערכת מבדקת את הנקודות הבאות:

✅ **Function Length** - אזהרה אם פונקציה ארוכה מ-20 שורות
✅ **File Length** - אזהרה אם קובץ ארוך מ-200 שורות
✅ **Unused Variables** - אזהרה על משתנים שהוגדרו אך לא שומשו
✅ **Missing Docstrings** - אזהרה אם פונקציה חסרה תיעוד
✨ **Bonus** - זיהוי משתנים בעברית (e.g., `מספר` במקום `number`)

## 📈 גרפים שנוצרים

1. **Histogram** - התפלגות אורך הפונקציות
2. **Pie Chart** - מספר בעיות לפי סוג
3. **Bar Chart** - מספר בעיות לפי קובץ

## 🛠️ How wit push works

כשמפעילים `wit push`:

1. קובץ `push.py` אוסף את כל קבצי Python
2. משדר אותם ל-FastAPI server (http://127.0.0.1:8000)
3. ה-server מנתח את הקבצים עם AST
4. מחזיר התראות ובעיות
5. `push()` מדפיס את התוצאות באופן קריא

## ⚡ דוגמה מלאה

**Terminal 1 - הפעל את ה-server:**
```powershell
cd C:\Users\PC\Desktop\projectPython\server
python main.py
```

**Terminal 2 - הריץ wit push:**
```powershell
cd C:\Users\PC\Desktop\projectPython\wit
python -c "from wit import push; push()"
```

**Output:**
```
🚀 מתחיל wit push...
📁 נמצאו 10 קבצים לניתוח
📊 שליחה לניתוח התראות...
✅ ניתוח התראות הסתיים!
📌 סך הכל בעיות: 24

🔴 בעיות שנמצאו:
  [add.py] Missing Docstring: לפונקציה 'add_file' חסר תיעוד
  [checkout.py] Function Length: הפונקציה 'move_checkout' ארוכה מדי
  [commit.py] File Length: קובץ מעל 200 שורות
  ... ו21 בעיות נוס
```

## 🔗 קישורים שימושיים

- FastAPI Docs: http://127.0.0.1:8000/docs
- Python AST Module: https://docs.python.org/3/library/ast.html
- Matplotlib: https://matplotlib.org/

## 📝 הערות חשובות

- ה-server חייב לרוץ לפני שמפעילים `wit push`
- הקבצים משודרים דרך HTTP
- התוצאות מובנות וקלות לקריאה
- גרפים נשמרים בתיקיה של ה-server

---

**GitHub**: HadassaAvimorNew

