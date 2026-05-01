from fastapi import FastAPI
from agent import run_agent

app = FastAPI()

@app.get("/run")
def run(input: str):
    return {"response": run_agent(input)}