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
import asyncio
from fastapi import FastAPI, File, UploadFile
from typing import List

from analyzer import analyze_pushed_files
from graphes import generate_all_graphs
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
        analysis_result = await asyncio.to_thread(analyze_pushed_files, files)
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
        analysis_result = await asyncio.to_thread(analyze_pushed_files, files)
        graphs_paths = await asyncio.to_thread(generate_all_graphs, analysis_result)
        return {
            "status": "success",
            "summary": {
                "total_files": len(files),
                "total_issues": len(analysis_result["issues"]),
                "total_functions": len(analysis_result["function_lengths"])
            },
            "issues": analysis_result["issues"],
            "graphs": graphs_paths  # כאן אנחנו מחזירים את נתיבי הגרפים שהיא יצרה
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }