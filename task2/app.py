from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
import sqlite3
import pickle
import jwt
import datetime
import logging
import uvicorn

app = FastAPI()

SECRET_KEY = "my_secret_key"

with open("housing_model.pkl", "rb") as file:
    model = pickle.load(file)


logging.basicConfig(
    filename="api.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


connection = sqlite3.connect(
    "database.db",
    check_same_thread=False
)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT
)
""")

connection.commit()


security = HTTPBearer()


class RegisterSchema(BaseModel):
    email: str
    password: str

class LoginSchema(BaseModel):
    email: str
    password: str

class PredictionSchema(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    stories: int
    mainroad: int
    guestroom: int
    basement: int
    hotwaterheating: int
    airconditioning: int
    parking: int
    prefarea: int
    furnishingstatus: int

def api_response(success, status_code, message, data):
    return {
        "meta": {
            "success": success,
            "status_code": status_code,
            "message": message
        },
        "data": data
    }

def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )
        return payload

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )


@app.post("/register")
def register(user: RegisterSchema):

    try:

        cursor.execute(
            """
            INSERT INTO users(email,password)
            VALUES (?,?)
            """,
            (user.email, user.password)
        )

        connection.commit()

        return api_response(
            True,
            201,
            "User registered successfully",
            {}
        )

    except Exception as exception:

        return api_response(
            False,
            400,
            str(exception),
            {}
        )
@app.post("/login")
def login(user: LoginSchema):

    try:

        cursor.execute(
            """
            SELECT * FROM users
            WHERE email=? AND password=?
            """,
            (user.email, user.password)
        )

        existing_user = cursor.fetchone()

        if not existing_user:

            return api_response(
                False,
                401,
                "Invalid credentials",
                {}
            )

        token = jwt.encode(
            {
                "email": user.email,
                "exp": datetime.datetime.utcnow()
                + datetime.timedelta(hours=2)
            },
            SECRET_KEY,
            algorithm="HS256"
        )

        return api_response(
            True,
            200,
            "Login successful",
            {
                "access_token": token
            }
        )

    except Exception as exception:

        return api_response(
            False,
            400,
            str(exception),
            {}
        )
@app.post("/predict")
def predict(
    prediction_data: PredictionSchema,
    payload: dict = Depends(verify_token)
):

    try:

        values = [[
            prediction_data.area,
            prediction_data.bedrooms,
            prediction_data.bathrooms,
            prediction_data.stories,
            prediction_data.mainroad,
            prediction_data.guestroom,
            prediction_data.basement,
            prediction_data.hotwaterheating,
            prediction_data.airconditioning,
            prediction_data.parking,
            prediction_data.prefarea,
            prediction_data.furnishingstatus
        ]]

        prediction = model.predict(values)[0]

        response_data = {
            "predicted_price": float(prediction)
        }

        logging.info({
            "endpoint": "/predict",
            "payload": prediction_data.dict(),
            "response": response_data
        })

        return api_response(
            True,
            200,
            "Prediction successful",
            response_data
        )

    except Exception as exception:

        return api_response(
            False,
            400,
            str(exception),
            {}
        )
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)