from pydantic import BaseModel


class Transaction(BaseModel):

    Amount: float

    Hour: int

    Merchant: str

    Location: str

    Device: str

    Card_Type: str

    International: int

    Weekend: int

    Previous_Fraud: int



class PredictionResponse(BaseModel):

    prediction: str

    probability: float

    risk_score: float

    status: str

    reasons: list[str]