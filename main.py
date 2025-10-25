from fastapi import FastAPI, Request
import uvicorn
from pydantic import BaseModel
import pywhatkit

app = FastAPI()

class Message(BaseModel):
    to: str
    message: str

@app.post("/send")
async def send_message(request: Request):
    data = await request.json()
    phone_number = data['to']
    message_text = data['message']

    if not phone_number or not message_text:
        return {"status": "error", "message": "Phone number and message cannot be empty."}
    
    try:
        pywhatkit.sendwhatmsg_instantly(phone_number, message_text, wait_time=10, tab_close=True)
        return {"status": "success", "message": "Message sent successfully."}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    # Run FastAPI app on port 8972 (you can change if needed)
    uvicorn.run("main:app", host="0.0.0.0", port=8972, reload=True)