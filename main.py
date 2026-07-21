from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: float
    days_in_actual_month: float
    spec: str


@app.post("/charge")
def calculate_charge(request: ProrationRequest):
    price_difference = request.new_price - request.old_price

    if request.spec == "v1":
        charge = price_difference * (request.days_remaining / 30)

    elif request.spec == "v2":
        charge = price_difference * (
            request.days_remaining / request.days_in_actual_month
        )

    else:
        return {"error": "Unsupported specification"}

    return {
        "charge": round(charge, 2)
    }