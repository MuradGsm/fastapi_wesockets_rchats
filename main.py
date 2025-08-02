from fastapi import FastAPI, WebSocket, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI()
templates = Jinja2Templates(directory="templates")

connected_clients = {}

@app.get("/", response_class=HTMLResponse)
async def get(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

async def broadcast_clients():
    users = list(connected_clients.keys())
    message = "[SERVER] Подключены: " + ", ".join(users)
    for ws in connected_clients.values():
        await ws.send_text(message)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    name = await websocket.receive_text()
    connected_clients[name] = websocket
    await broadcast_clients()

    try:
      while True:
        msg = await websocket.receive_text()

        if msg.startswith("@"):
            try:
                target_name, message = msg[1:].split(" ", 1)
                if target_name in connected_clients:
                    await connected_clients[target_name].send_text(f"[{name} -> you]: {message}")
                else:
                    await websocket.send_text(f"[SERVER] Пользователь {target_name} не найден")
            except ValueError:
                await websocket.send_text("[SERVER] Неверный формат. Используйте: @имя сообщение")
        else:
            for user, ws in connected_clients.items():
                if ws != websocket:
                    await ws.send_text(f"{name}: {msg}")
    except:
        del connected_clients[name]
        await websocket.close()
        await broadcast_clients()
