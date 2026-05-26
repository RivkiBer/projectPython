#
# import os
# import ast
# import re
#
#
# def analyze_project_efficiently(directory_path: str) -> list:
#     print("analyze")
#     all_issues = []
#
#     # 1. סריקת התיקייה (os.walk היא הדרך היעילה ביותר בפייתון למעבר על תיקיות)
#     for root, dirs, files in os.walk(directory_path):
#
#
#         # דילוג על תיקיות מערכת פנימיות כדי לא לבזבז זמן קריאה
#         if '.wit' in root or '.git' in root or '__pycache__' in root:
#             continue
#
#         for file in files:
#             if file.endswith('.py'):
#                 file_path = os.path.join(root, file)
#
#                 # 2. קריאת תוכן הקובץ לטקסט (זה מה ש-AST צריך!)
#                 with open(file_path, "r", encoding="utf-8") as f:
#                     source_code = f.read()
#
#
#                 # בדיקה 1 (ללא AST, כי היא ברמת הקובץ): אורך הקובץ
#                 lines = source_code.splitlines()
#
#                 if len(lines) > 200:
#                     all_issues.append({"file": file, "type": "File Length", "msg": "קובץ מעל 200 שורות"})
#                 else:
#                      print("success")
#
#                 # ==========================================
#                 # 3. כאן מתחיל השימוש היעיל ב-AST!
#                 # ==========================================
#
#                 # המרת הטקסט של הקובץ לעץ אבסטרקטי
#                 try:
#                     tree = ast.parse(source_code, filename=file)
#                 except SyntaxError as e:
#                     all_issues.append({"file": file, "type": "Syntax Error", "msg": str(e)})
#                     continue  # עוברים לקובץ הבא אם אי אפשר לפרסר את הנוכחי
#
#                 # 4. סריקה יעילה (Single Pass): עוברים על העץ פעם אחת בלבד!
#                 for node in ast.walk(tree):
#
#                     # אם נתקלנו בפונקציה -> נבדוק את כל חוקי הפונקציות
#                     if isinstance(node, ast.FunctionDef):
#
#                         # בדיקת אורך
#                         func_length = node.end_lineno - node.lineno
#                         if func_length > 20:
#                             all_issues.append(
#                                 {"file": file, "type": "Function Length", "msg": f"הפונקציה {node.name} ארוכה מדי"})
#
#                         # בדיקת דוקסטרינג
#                         if ast.get_docstring(node) is None:
#                             all_issues.append(
#                                 {"file": file, "type": "Missing Docstring", "msg": f"לפונקציה {node.name} חסר תיעוד"})
#
#                     # אם נתקלנו בהשמת משתנה -> נבדוק את חוקי המשתנים (בונוס עברית)
#                     elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
#                         if re.search(r'[\u0590-\u05fe]', node.id):
#                             all_issues.append(
#                                 {"file": file, "type": "Hebrew Variable", "msg": f"המשתנה {node.id} בעברית"})
#
#     return all_issues
import os
import ast
import re


def analyze_project_efficiently(target_path: str) -> list:
    all_issues = []
    files_to_scan = []

    # 1. שלב האיסוף: הופכים את הקלט לרשימת קבצים אחידה
    if os.path.isfile(target_path) and target_path.endswith('.py'):
        # אם זה קובץ בודד - פשוט מכניסים אותו לרשימה
        files_to_scan.append(target_path)

    elif os.path.isdir(target_path):
        # אם זו תיקייה - אוספים את כל הקבצים שבתוכה
        for root, dirs, files in os.walk(target_path):
            if '.wit' in root or '.git' in root or '__pycache__' in root:
                continue
            for file in files:
                if file.endswith('.py'):
                    files_to_scan.append(os.path.join(root, file))
    else:
        print(f"⚠️ הנתיב {target_path} אינו תקין או שאינו קובץ פייתון.")
        return all_issues

    # 2. שלב הניתוח: לולאה אחת יחידה שרצה על כל הקבצים שברשימה
    for file_path in files_to_scan:
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                source_code = f.read()

            # בדיקת אורך קובץ
            lines = source_code.splitlines()
            if len(lines) > 200:
                all_issues.append({"file": file_path, "type": "File Length", "msg": "קובץ מעל 200 שורות"})

            # יצירת עץ AST
            tree = ast.parse(source_code, filename=os.path.basename(file_path))

            # סריקת העץ (Single Pass)
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    func_length = node.end_lineno - node.lineno
                    if func_length > 20:
                        all_issues.append(
                            {"file": file_path, "type": "Function Length", "msg": f"הפונקציה '{node.name}' ארוכה מדי"})
                    if ast.get_docstring(node) is None:
                        all_issues.append({"file": file_path, "type": "Missing Docstring",
                                           "msg": f"לפונקציה '{node.name}' חסר תיעוד"})

                elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                    if re.search(r'[\u0590-\u05fe]', node.id):
                        all_issues.append(
                            {"file": file_path, "type": "Hebrew Variable", "msg": f"המשתנה '{node.id}' מכיל עברית"})

        except SyntaxError as e:
            all_issues.append({"file": file_path, "type": "Syntax Error", "msg": f"שגיאת סינטקס: {e}"})
        except Exception as e:
            all_issues.append({"file": file_path, "type": "File Error", "msg": f"שגיאה בקריאת הקובץ: {e}"})

    return all_issues