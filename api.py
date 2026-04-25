import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

import engine

app = FastAPI(title="AlphaLabLite")


class ExecuteRequest(BaseModel):
    script: str


class ExecuteResponse(BaseModel):
    message: str
    result: str


@app.post("/execute", response_model=ExecuteResponse)
def execute(body: ExecuteRequest) -> ExecuteResponse:
    try:
        script_id = engine.execute(body.script)
    except (SyntaxError, ValueError, KeyError) as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return ExecuteResponse(message="Script successfully executed", result=script_id)


@app.get("/view/{script_id}")
def view(script_id: str, items: list[str] = Query(...)) -> dict:
    try:
        return engine.view(script_id, items)
    except KeyError as exc:
        detail = str(exc)
        if "No script found" in detail:
            raise HTTPException(status_code=404, detail=detail)
        raise HTTPException(status_code=400, detail=detail)
