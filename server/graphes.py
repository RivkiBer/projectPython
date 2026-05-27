import matplotlib.pyplot as plt


def create_function_length_histogram(function_lengths):
    if not function_lengths:
        return None
    plt.figure(figsize=(8, 5))
    plt.hist(function_lengths)
    plt.title("Function Length Distribution")

    plt.xlabel("Function Length")

    plt.ylabel("Number Of Functions")
    file_path = "function_histogram.png"
    plt.savefig(file_path)
    plt.close()

    return file_path


def generate_all_graphs(analysis_result: dict) -> dict:
    """
    פונקציה כללית (Orchestrator) המנהלת את יצירת כל הגרפים במערכת.
    מקבלת את מילון תוצאות הניתוח ומחזירה מילון עם נתיבי הקבצים שנוצרו.
    """
    # שליפת המידע הרלוונטי מתוך מילון התוצאות
    function_lengths = analysis_result.get("function_lengths", [])

    # מילון שבו נרכז את כל נתיבי הגרפים שיוצרו בהצלחה
    generated_files = {}

    # 1. הפעלת הגרף הראשון - היסטוגרמה
    hist_path = create_function_length_histogram(function_lengths)
    if hist_path:
        generated_files["histogram"] = hist_path

    # בהמשך, כשנרצה להוסיף את גרף העוגה או העמודות,
    # פשוט נקרא להם מכאן ונכניס למילון generated_files

    return generated_files