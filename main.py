from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: int
    days_in_actual_month: int
    spec: str   # "v1" or "v2"

class ProrationResponse(BaseModel):
    charge: float

@app.post("/charge", response_model=ProrationResponse)
def calculate_charge(req: ProrationRequest):
    diff = req.new_price - req.old_price

    if req.spec == "v1":
        divisor = 30
    elif req.spec == "v2":
        divisor = req.days_in_actual_month
    else:
        raise ValueError("Invalid spec version")

    charge = diff * (req.days_remaining / divisor)
    return ProrationResponse(charge=round(charge, 2))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
