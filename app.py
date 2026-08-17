from fastapi import FastAPI,HTTPException
from datetime import date
app=FastAPI(title="Audit Remediation Console");findings={};events=[]
@app.get("/health")
def health():return {"status":"ok","lan_ready":True}
def state(f):
 if f["status"]=="CLOSED":return f["status"]
 return "OVERDUE" if f["due_date"]<date.today().isoformat() else "OPEN"
@app.post("/api/findings")
def create(p:dict):
 if not p.get("id") or not p.get("owner") or not p.get("due_date"):raise HTTPException(400,"id owner and due_date required")
 if p["id"] in findings:return {"duplicate":True,"finding":findings[p["id"]]}
 findings[p["id"]]={"id":p["id"],"owner":p["owner"],"due_date":p["due_date"],"status":"OPEN","evidence":[]};events.append({"action":"created","id":p["id"]});return findings[p["id"]]
@app.post("/api/findings/{fid}/evidence")
def evidence(fid:str,p:dict):
 if fid not in findings:raise HTTPException(404,"finding not found")
 findings[fid]["evidence"].append(p.get("reference","unknown"));return findings[fid]
@app.post("/api/findings/{fid}/close")
def close(fid:str):
 if fid not in findings:raise HTTPException(404,"finding not found")
 if not findings[fid]["evidence"]:raise HTTPException(409,"evidence required")
 findings[fid]["status"]="CLOSED";events.append({"action":"closed","id":fid});return findings[fid]
