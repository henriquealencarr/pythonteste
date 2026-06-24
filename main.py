from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/alterar-dados")
async def alterar_dados(request: Request):
    body = await request.json()
    print(body)
    return {"status": "ok", "data": body}
