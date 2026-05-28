#
# import os
# import ast
# import re
#
#
# def analyze_project_efficiently(target_path: str) -> list:
#     all_issues = []
#     files_to_scan = []
#
#     # 1. שלב האיסוף: הופכים את הקלט לרשימת קבצים אחידה
#     if os.path.isfile(target_path) and target_path.endswith('.py'):
#         # אם זה קובץ בודד - פשוט מכניסים אותו לרשימה
#         files_to_scan.append(target_path)
#
#     elif os.path.isdir(target_path):
#         # אם זו תיקייה - אוספים את כל הקבצים שבתוכה
#         for root, dirs, files in os.walk(target_path):
#             if '.wit' in root or '.git' in root or '__pycache__' in root:
#                 continue
#             for file in files:
#                 if file.endswith('.py'):
#                     files_to_scan.append(os.path.join(root, file))
#     else:
#         print(f"⚠️ הנתיב {target_path} אינו תקין או שאינו קובץ פייתון.")
#         return all_issues
#
#     # 2. שלב הניתוח: לולאה אחת יחידה שרצה על כל הקבצים שברשימה
#     for file_path in files_to_scan:
#         try:
#             with open(file_path, "r", encoding="utf-8") as f:
#                 source_code = f.read()
#
#             # בדיקת אורך קובץ
#             lines = source_code.splitlines()
#             if len(lines) > 200:
#                 all_issues.append({"file": file_path, "type": "File Length", "msg": "קובץ מעל 200 שורות"})
#
#             # יצירת עץ AST
#             tree = ast.parse(source_code, filename=os.path.basename(file_path))
#
#             # סריקת העץ (Single Pass)
#             for node in ast.walk(tree):
#                 if isinstance(node, ast.FunctionDef):
#                     func_length = node.end_lineno - node.lineno
#                     if func_length > 20:
#                         all_issues.append(
#                             {"file": file_path, "type": "Function Length", "msg": f"הפונקציה '{node.name}' ארוכה מדי"})
#                     if ast.get_docstring(node) is None:
#                         all_issues.append({"file": file_path, "type": "Missing Docstring",
#                                            "msg": f"לפונקציה '{node.name}' חסר תיעוד"})
#
#                 elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
#                     if re.search(r'[\u0590-\u05fe]', node.id):
#                         all_issues.append(
#                             {"file": file_path, "type": "Hebrew Variable", "msg": f"המשתנה '{node.id}' מכיל עברית"})
#
#         except SyntaxError as e:
#             all_issues.append({"file": file_path, "type": "Syntax Error", "msg": f"שגיאת סינטקס: {e}"})
#         except Exception as e:
#             all_issues.append({"file": file_path, "type": "File Error", "msg": f"שגיאה בקריאת הקובץ: {e}"})
#
#     return all_issues
import ast
import re


def analyze_pushed_files(files: list) -> dict:
    """
    מקבלת רשימת קבצים שהגיעו מהרשת (FastAPI),
    ומחזירה דיקשנרי עם כל הנתונים הנדרשים לדרישות (שגיאות ונתונים לגרפים).
    """
    all_issues = []
    function_lengths = []  # נשמור בשביל הגרף (היסטוגרמה) בהמשך

    for file in files:
        if not file.filename.endswith('.py'):
            continue

        # קריאה ישירות מה-RAM והמרה לטקסט
        # קריאה ישירות מה-RAM והמרה לטקסט
        content = file.file.read()

        # מחזיר את הסמן להתחלה (למקרה שישתמשו שוב בקובץ)
        file.file.seek(0)

        try:
            source_code = content.decode("utf-8")

        except UnicodeDecodeError:
            all_issues.append({
                "file": file.filename,
                "type": "Encoding Error",
                "msg": "הקובץ אינו בקידוד UTF-8"
            })

            continue

        file_name = file.filename
        # 1. בדיקת אורך קובץ
        lines = source_code.splitlines()
        if len(lines) > 200:
            all_issues.append({"file": file_name, "type": "File Length", "msg": "קובץ מעל 200 שורות"})

        try:
            tree = ast.parse(source_code, filename=file_name)

            # משתנים שנצטרך לעקוב אחריהם בשביל בדיקת משתנים שלא שומשו
            assigned_variables = set()
            used_variables = set()

            for node in ast.walk(tree):
                # 2. בדיקות לפונקציות
                if isinstance(node, ast.FunctionDef):
                    func_length = node.end_lineno - node.lineno+1
                    function_lengths.append(func_length)  # נתון לגרף

                    if func_length > 20:
                        all_issues.append(
                            {"file": file_name, "type": "Function Length", "msg": f"הפונקציה '{node.name}' ארוכה מדי"})

                    if ast.get_docstring(node) is None:
                        all_issues.append({"file": file_name, "type": "Missing Docstring",
                                           "msg": f"לפונקציה '{node.name}' חסר תיעוד"})

                # 3. איסוף משתנים (לבדיקת Unused)
                elif isinstance(node, ast.Name):
                    if isinstance(node.ctx, ast.Store):
                        assigned_variables.add(node.id)
                        # בונוס: בדיקת עברית במעמד ההשמה
                        if re.search(r'[\u0590-\u05fe]', node.id):
                            all_issues.append(
                                {"file": file_name, "type": "Hebrew Variable", "msg": f"המשתנה '{node.id}' מכיל עברית"})
                    elif isinstance(node.ctx, ast.Load):
                        used_variables.add(node.id)

            # 4. בדיקת משתנים שלא שומשו (היו בהשמה אך לא בקריאה)
            unused = assigned_variables - used_variables
            for var in unused:
                all_issues.append(
                    {"file": file_name, "type": "Unused Variable", "msg": f"המשתנה '{var}' הוגדר אך לא שומש"})

        except SyntaxError as e:
            all_issues.append({"file": file_name, "type": "Syntax Error", "msg": f"שגיאת סינטקס: {e}"})

    return {
        "issues": all_issues,
        "function_lengths": function_lengths
    }