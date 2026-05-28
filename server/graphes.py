import matplotlib
import matplotlib.pyplot as plt
from collections import Counter

import uuid  # חובה בראש הקובץ!
def create_function_length_histogram(function_lengths):
    """יוצרת היסטוגרמה של התפלגות אורכי הפונקציות"""
    if not function_lengths:
        return None

    # יצירת פיגור בגודל ו-DPI גבוה לאיכות טובה
    plt.figure(figsize=(10, 6), dpi=300)

    # היסטוגרמה עם צבע כחול, קו שחור סביב כל בר, ו-grid לעזרה בקריאה
    plt.hist(function_lengths, bins=15, color='#3498db', edgecolor='black', alpha=0.7)

    plt.title("Function Length Distribution", fontsize=14, fontweight='bold', pad=20)
    plt.xlabel("Function Length (lines)", fontsize=12, fontweight='bold')
    plt.ylabel("Number Of Functions", fontsize=12, fontweight='bold')

    # הוסף grid לעזרה בקריאת הערכים
    plt.grid(axis='y', alpha=0.3, linestyle='--')

    # tight layout כדי שהתוויות לא יחתכו
    plt.tight_layout()

    unique_id = uuid.uuid4().hex[:8]
    file_path = f"function_histogram_{unique_id}.png"
    plt.savefig(file_path, dpi=300, bbox_inches='tight')
    plt.close()

    return file_path


def create_issue_types_pie_chart(issues):
    """
    יוצרת Pie Chart המציג את התפלגות סוגי הבעיות שנמצאו בניתוח.

    Args:
        issues (list): רשימת מילונים של בעיות, כל אחד כולל "type"

    Returns:
        str: נתיב הקובץ של הגרף (PNG), או None אם אין בעיות
    """
    # 1. בדיקה: אם אין בעיות, לא ניצור גרף
    if not issues:
        return None

    # 2. ספירת סוגי הבעיות
    issue_types_list = [issue["type"] for issue in issues]
    issue_counts = Counter(issue_types_list)

    # 3. הכנת הנתונים לגרף
    labels = list(issue_counts.keys())
    counts = list(issue_counts.values())

    # 4. יצירת חלון גרף חדש בגודל ו-DPI גבוה
    plt.figure(figsize=(10, 8), dpi=300)

    # 5. הגדרת צבעים יפים וקונסיסטנטיים לכל סוג
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E2']
    colors = colors * ((len(labels) // len(colors)) + 1)
    colors = colors[:len(labels)]

    # 6. יצירת ה-Pie Chart עם שיפורים
    explode = [0.05 if i == 0 else 0.02 for i in range(len(labels))]
    plt.pie(counts, labels=labels, autopct='%1.1f%%', startangle=90,
            colors=colors, explode=explode, shadow=True, textprops={'fontsize': 10})

    # 7. הוספת כותרת לגרף
    plt.title("Issues Distribution by Type", fontsize=14, fontweight='bold', pad=20)

    # 8. tight layout
    plt.tight_layout()

    # 9. שמירת הגרף כ-PNG
    unique_id = uuid.uuid4().hex[:8]
    file_path = f"issues_pie_chart_{unique_id}.png"
    plt.savefig(file_path, dpi=300, bbox_inches='tight')

    # 10. סגירת החלון
    plt.close()

    # 11. החזרת הנתיב
    return file_path


def create_issues_per_file_bar_chart(issues):
    """
    יוצרת Bar Chart המציג את מספר הבעיות בכל קובץ.

    Args:
        issues (list): רשימת מילונים של בעיות, כל אחד כולל "file"

    Returns:
        str: נתיב הקובץ של הגרף (PNG), או None אם אין בעיות
    """
    # 1. בדיקה: אם אין בעיות, לא ניצור גרף
    if not issues:
        return None

    # 2. ספירת הבעיות לפי קובץ
    files_list = [issue["file"] for issue in issues]
    files_counts = Counter(files_list)

    # 3. הכנת הנתונים לגרף
    file_names = list(files_counts.keys())
    issue_counts = list(files_counts.values())

    # 4. יצירת חלון גרף חדש בגודל ו-DPI גבוה
    plt.figure(figsize=(12, 6), dpi=300)

    # 5. יצירת Bar Chart עם צבע ירוק
    bars = plt.bar(range(len(file_names)), issue_counts, color='#27AE60', edgecolor='black', alpha=0.8)

    # 6. הוסף מספר על כל בר (כמה בעיות בדיוק)
    for i, bar in enumerate(bars):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontweight='bold', fontsize=9)

    # 7. הגדר את ציר ה-X עם שמות הקבצים
    plt.xticks(range(len(file_names)), file_names, rotation=45, ha='right')

    # 8. הוספת כותרות לצירים
    plt.title("Issues Per File", fontsize=14, fontweight='bold', pad=20)
    plt.xlabel("File Name", fontsize=12, fontweight='bold')
    plt.ylabel("Number of Issues", fontsize=12, fontweight='bold')

    # 9. הוסף grid בציר Y לעזרה בקריאה
    plt.grid(axis='y', alpha=0.3, linestyle='--')

    # 10. tight layout כדי שהתוויות לא יחתכו
    plt.tight_layout()

    # 11. שמירת הגרף כ-PNG
    unique_id = uuid.uuid4().hex[:8]
    file_path = f"issues_per_file_bar_chart_{unique_id}.png"
    plt.savefig(file_path, dpi=300, bbox_inches='tight')

    # 12. סגירת החלון
    plt.close()

    # 13. החזרת הנתיב
    return file_path


def generate_all_graphs(analysis_result: dict) -> dict:
    """
    פונקציה כללית (Orchestrator) המנהלת את יצירת כל הגרפים במערכת.
    מקבלת את מילון תוצאות הניתוח ומחזירה מילון עם נתיבי הקבצים שנוצרו.
    """
    # שליפת המידע הרלוונטי מתוך מילון התוצאות
    function_lengths = analysis_result.get("function_lengths", [])
    issues = analysis_result.get("issues", [])

    # מילון שבו נרכז את כל נתיבי הגרפים שיוצרו בהצלחה
    generated_files = {}

    # 1. הפעלת הגרף הראשון - היסטוגרמה
    hist_path = create_function_length_histogram(function_lengths)
    if hist_path:
        generated_files["histogram"] = hist_path

    # 2. הפעלת הגרף השני - עוגה של סוגי הבעיות
    pie_path = create_issue_types_pie_chart(issues)
    if pie_path:
        generated_files["pie_chart"] = pie_path

    # 3. הפעלת הגרף השלישי - Bar Chart של מספר הבעיות בכל קובץ
    bar_path = create_issues_per_file_bar_chart(issues)
    if bar_path:
        generated_files["bar_chart"] = bar_path

    # בהמשך, כשנרצה להוסיף Line Graph או גרפים נוספים,
    # פשוט נקרא להם מכאן ונכניס למילון generated_files

    return generated_files