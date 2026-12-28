from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health() -> dict[str , str]:
    return {"status" : "ok"}


@app.get("/companies/{company_id}")
def get_company(company_id: int) -> dict[str, int]:
    return {"company_id": company_id}