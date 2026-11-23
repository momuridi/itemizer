import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel, field_validator

app = FastAPI()
ITEMS: list[dict] = []


class ItemCreate(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("name must not be empty")
        return cleaned


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/items")
def list_items():
    return {"items": ITEMS}


@app.post("/items", status_code=201)
def create_item(payload: ItemCreate):
    item = {"id": len(ITEMS) + 1, "name": payload.name}
    ITEMS.append(item)
    return item


def main() -> None:
    uvicorn.run("itemizer.cli.main:app", host="0.0.0.0", port=8000)