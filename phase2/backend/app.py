from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from .knowledge_base import KnowledgeBase
from .dialogue_manager import DialogueManager
from .forward_chaining import forward_chain
from .backward_chaining import backward_chain
from .resolution import resolution_prove

BASE=Path(__file__).resolve().parent.parent
app=FastAPI(title='CareerMate AI',version='2.0.0',description='Offline knowledge-based educational chatbot')
kb=KnowledgeBase();dialogue=DialogueManager(kb)
app.mount('/static',StaticFiles(directory=BASE/'frontend'),name='static')
class ChatRequest(BaseModel):message:str
class ReasonRequest(BaseModel):query:str
@app.get('/')
def home():return FileResponse(BASE/'frontend'/'index.html')
@app.get('/api/health')
def health():return {'status':'ok','application':'CareerMate AI','mode':'offline','facts':len(kb.facts),'rules':len(kb.rules)}
@app.post('/api/chat')
def chat(req:ChatRequest):return dialogue.respond(req.message)
@app.get('/api/knowledge-base')
def knowledge():return {'total_facts':len(kb.facts),'total_rules':len(kb.rules),'facts':kb.display_facts(),'rules':kb.display_rules()}
@app.get('/api/topics')
def topics():
 from .educational_content import list_topics
 return {'topics':list_topics()}
@app.post('/api/reason')
def reason(req:ReasonRequest):
 try:return {'query':req.query,'forward':forward_chain(kb,req.query),'backward':backward_chain(kb,req.query),'resolution':resolution_prove(kb,req.query)}
 except Exception as e:return {'error':str(e),'query':req.query}
@app.post('/api/clear-context')
def clear():dialogue.clear();return {'status':'cleared'}
