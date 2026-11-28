import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from routers.stocks import router as stocks_router
from routers.portfolio import router as portfolio_router

app = FastAPI(
    title="Real-Time Stock Analytics & Technical Signals API",
    description="FastAPI service for financial quotes, technical indicators (SMA 20/50, RSI 14, MACD), and rule-based recommendations.",
    version="1.0.0"
)

# Enable CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:8000", "http://127.0.0.1:8000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(stocks_router)
app.include_router(portfolio_router)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/", response_class=HTMLResponse)
def root():
    index_file = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_file):
        with open(index_file, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    return {
        "service": "AlphaPulse India - Groww Stock & Bond Portfolio Tracker",
        "status": "online",
        "interactive_api_docs": "http://127.0.0.1:8000/docs"
    }

@app.get("/api/portfolio/download-excel")
def download_excel():
    # Excel workbook location in my_stock folder
    excel_path = os.path.join(os.path.dirname(BASE_DIR), "My_Stock_Portfolio_Tracker.xlsx")
    if not os.path.exists(excel_path):
        excel_path = os.path.join(BASE_DIR, "My_Stock_Portfolio_Tracker.xlsx")
    if os.path.exists(excel_path):
        return FileResponse(
            excel_path,
            filename="My_Stock_Portfolio_Tracker.xlsx",
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    return {"error": "Excel file not found"}

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "fastapi-stock-backend"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    host = os.environ.get("HOST", "0.0.0.0")
    uvicorn.run("main:app", host=host, port=port, reload=False)
