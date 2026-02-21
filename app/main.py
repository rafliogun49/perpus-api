from fastapi import FastAPI
from app.router.book import router as book_router
from app.router.member import router as member_router
from app.router.borrowing import router as borrowing_router
from scalar_fastapi import get_scalar_api_reference

app = FastAPI(docs_url=None, redoc_url=None)

app.include_router(book_router)
app.include_router(member_router)
app.include_router(borrowing_router)

@app.get("/docs", include_in_schema=False)
def scalar_docs():
    return get_scalar_api_reference(
        openapi_url="/openapi.json",
        title="Perpus API"
    )