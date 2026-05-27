# from fastapi import FastAPI, File, UploadFile
# from typing import List
#
# app = FastAPI()
#
#
# @app.post("/alerts")
# async def get_alerts(files: List[UploadFile] = File(...)):
#     results = []
#     for file in files:
#         # חובה להשתמש ב-await בקריאה
#         content = await file.read()
#         results.append({"filename": file.filename, "size": len(content)})
#
#     # מחזירים מילון (שיהפוך אוטומטית ל-JSON)
#     return {"status": "success", "processed_files": results}
from fastapi import FastAPI, File, UploadFile
from typing import List

from analyzer import analyze_pushed_files

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "CodeGuard Analyzer Server Running"
    }


@app.post("/alerts")
async def get_alerts(files: list[UploadFile] = File(...)):
    """
    מקבל רשימת קבצי Python
    ומחזיר את כל ההתראות שנמצאו
    """

    try:
        analysis_result = analyze_pushed_files(files)

        return {
            "status": "success",
            "total_issues": len(analysis_result["issues"]),
            "issues": analysis_result["issues"]
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.post("/analyze")
async def analyze(files: List[UploadFile] = File(...)):
    """
    endpoint לניתוח מלא של קבצים
    """

    try:
        analysis_result = analyze_pushed_files(files)

        return {
            "status": "success",
            "summary": {
                "total_files": len(files),
                "total_issues": len(analysis_result["issues"]),
                "total_functions": len(analysis_result["function_lengths"])
            },
            "issues": analysis_result["issues"],
            "function_lengths": analysis_result["function_lengths"]
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }