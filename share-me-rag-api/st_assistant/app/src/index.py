from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/signup")
def sign_up():
    return

@app.get("/signin")
def sign_in():
    return

@app.get("/notes")
def get_notes():
    return

@app.get("/chats")
def get_conversations():
    return

@app.post("/chat-text")
def chat_text():
    return

@app.post("/chat-upload")
def chat_upload():
    return

@app.delete("/delete")
def delete(id:str):
    return

@app.get("/profile")
def user_profile():
    return

if __name__ == "__main__":
    uvicorn.run("index:app",host="127.0.0.1",port=8989,reload=True)
