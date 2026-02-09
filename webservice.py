from fastapi import FastAPI
from pydantic import BaseModel
from script import model, stoi, device
import torch
app = FastAPI()
items = []
from fastapi.middleware.cors import CORSMiddleware

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return pa

class TextPrompt(BaseModel):
    prompt : str
    max_tokens : int = 50

@app.post('/generate')
def create_item(data : TextPrompt):
    idx = torch.tensor([stoi[c] for c in data.prompt], dtype=torch.long)[None, ...].to(device)
    text = model.generate(idx, max_new_tokens=data.max_tokens, prompt=data.prompt)
    return text

    # return model.generate(idx, max_new_tokens=data.max_tokens, prompt=data.prompt)