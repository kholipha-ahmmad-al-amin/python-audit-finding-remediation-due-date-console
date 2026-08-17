from fastapi.testclient import TestClient
from app import app,state
def test_finding_evidence_and_close():
 c=TestClient(app);x=c.post('/api/findings',json={"id":"f1","owner":"team","due_date":"2999-01-01"}).json();assert state(x)=='OPEN';assert c.post('/api/findings/f1/close').status_code==409;c.post('/api/findings/f1/evidence',json={"reference":"ticket-1"});assert c.post('/api/findings/f1/close').json()['status']=='CLOSED'
def test_overdue():
 c=TestClient(app);x=c.post('/api/findings',json={"id":"f2","owner":"team","due_date":"2000-01-01"}).json();assert state(x)=='OVERDUE'
def test_health():assert TestClient(app).get('/health').json()['lan_ready']
