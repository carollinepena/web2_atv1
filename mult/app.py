from fastapi import FastAPI, HTTPException, Query
import socket

app = FastAPI()

def parse_number(value: str):
    try:
        # aceita int ou float
        if "." in value:
            return float(value)
        return int(value)
    except Exception:
        raise HTTPException(status_code=400, detail=f"Parâmetro inválido: {value}")

@app.get("/mult")
def multiply(op1: str = Query(...), op2: str = Query(...)):
    a = parse_number(op1)
    b = parse_number(op2)
    result = a * b
    return {
        "op1": a,
        "op2": b,
        "result": result,
        "host": socket.gethostname()
    }

# health root
@app.get("/")
def root():
    return {"status": "ok", "host": socket.gethostname()}
