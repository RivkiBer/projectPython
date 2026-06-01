from server import app

if __name__ == "__main__":
    import uvicorn

    print("🚀 מתחיל CodeGuard Server...")
    print("📡 Endpoint: http://127.0.0.1:8000")
    print("📊 Docs: http://127.0.0.1:8000/docs")

    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
