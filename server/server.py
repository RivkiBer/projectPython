import asyncio
import os
import shutil
import tempfile
from fastapi import FastAPI, File, UploadFile
from typing import List

from analyzer import analyze_pushed_files
from graphes import generate_all_graphs

app = FastAPI()


@app.get("/")
def home():
    """בדיקה שה-server פועל"""
    return {
        "message": "CodeGuard Analyzer Server Running",
        "endpoints": {
            "/alerts": "POST - קבלת התראות על בעיות בקוד",
            "/analyze": "POST - ניתוח מלא עם גרפים",
            "/": "GET - בדיקה שה-server פועל"
        }
    }


@app.post("/alerts")
async def get_alerts(files: List[UploadFile] = File(...)):
    """
    מקבל רשימת קבצי Python
    ומחזיר את כל ההתראות שנמצאו
    """
    try:
        # יצירת תיקייה זמנית
        with tempfile.TemporaryDirectory() as temp_dir:
            # שמירת כל הקבצים בתיקייה הזמנית
            for file in files:
                if file.filename.endswith('.py'):
                    temp_file_path = os.path.join(temp_dir, file.filename)

                    with open(temp_file_path, "wb") as buffer:
                        content = await file.read()
                        buffer.write(content)

            # ניתוח הקבצים
            analysis_result = await asyncio.to_thread(
                analyze_pushed_files,
                temp_dir
            )

            return {
                "status": "success",
                "total_issues": len(analysis_result.get("issues", [])),
                "issues": analysis_result.get("issues", [])
            }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }


@app.post("/analyze")
async def analyze(files: List[UploadFile] = File(...)):
    """
    endpoint לניתוח מלא של קבצים עם גרפים
    """
    try:
        # יצירת תיקייה זמנית
        with tempfile.TemporaryDirectory() as temp_dir:
            # שמירת כל הקבצים בתיקייה הזמנית
            for file in files:
                if file.filename.endswith('.py'):
                    temp_file_path = os.path.join(temp_dir, file.filename)

                    with open(temp_file_path, "wb") as buffer:
                        content = await file.read()
                        buffer.write(content)

            # ניתוח הקבצים
            analysis_result = await asyncio.to_thread(
                analyze_pushed_files,
                temp_dir
            )

            # יצירת גרפים
            graphs_paths = await asyncio.to_thread(
                generate_all_graphs,
                analysis_result
            )

            return {
                "status": "success",
                "summary": {
                    "total_files": len(files),
                    "total_issues": len(analysis_result.get("issues", [])),
                    "total_functions": len(analysis_result.get("function_lengths", []))
                },
                "issues": analysis_result.get("issues", []),
                "graphs": graphs_paths
            }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }