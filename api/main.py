import json
from pathlib import Path
from typing import Literal
import joblib, pandas as pd, tensorflow as tf
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field
from common import preparer

A = Path(__file__).parent.parent / "artifacts"
model = tf.keras.models.load_model(A / "mlp.keras")
prep = joblib.load(A / "preprocess.joblib")
meta = json.loads((A / "meta.json").read_text())
YN = Literal["no", "yes", "unknown"]

class Client(BaseModel):
    model_config = ConfigDict(extra="forbid")
    age: int = Field(ge=17, le=100)
    job: Literal["admin.", "blue-collar", "entrepreneur", "housemaid", "management", "retired",
                 "self-employed", "services", "student", "technician", "unemployed", "unknown"]
    marital: Literal["divorced", "married", "single", "unknown"]
    education: Literal["basic.4y", "basic.6y", "basic.9y", "high.school", "illiterate",
                       "professional.course", "university.degree", "unknown"]
    default: YN
    housing: YN
    loan: YN
    contact: Literal["cellular", "telephone"]
    month: Literal["mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
    day_of_week: Literal["mon", "tue", "wed", "thu", "fri"]
    campaign: int = Field(ge=1, le=100)
    pdays: int = Field(ge=0, le=999)
    previous: int = Field(ge=0, le=50)
    poutcome: Literal["failure", "nonexistent", "success"]
    emp_var_rate: float = Field(alias="emp.var.rate", ge=-5, le=5)
    cons_price_idx: float = Field(alias="cons.price.idx", ge=85, le=105)
    cons_conf_idx: float = Field(alias="cons.conf.idx", ge=-60, le=0)
    euribor3m: float = Field(ge=-1, le=10)
    nr_employed: float = Field(alias="nr.employed", ge=4500, le=5500)

app = FastAPI(title="Souscription à un dépôt à terme")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(client: Client):
    X = preparer(pd.DataFrame([client.model_dump(by_alias=True)]))[meta["features"]]
    p = float(model.predict(prep.transform(X), verbose=0)[0, 0])
    return {"probabilite": p, "seuil": meta["seuil"],
            "prediction": "yes" if p >= meta["seuil"] else "no"}
