from fastapi import FastAPI
app=FastAPI(title='obsidian-vault')
@app.get('/api/health')
def h(): return {'status':'ok','node':'obsidian-vault'}
