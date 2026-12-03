from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel, Field

api = FastAPI() 


records = [
    {
        "id": 101,
        "title": "Edit intro reel",
        "owner": "AERIS",
        "priority": "high",
        "completed": False,
        "tags": ["video", "reels", "client"],
        "metrics": {"views": 12400, "duration_sec": 45},
    },
    {
        "id": 102,
        "title": "Build Pydantic extractor",
        "owner": "Kamlesh",
        "priority": "medium",
        "completed": True,
        "tags": ["python", "ai", "groq"],
        "metrics": {"views": 0, "duration_sec": 0},
    },
    {
        "id": 103,
        "title": "Review Thermodynamics notes",
        "owner": "Kamlesh",
        "priority": "low",
        "completed": False,
        "tags": ["study", "mme"],
        "metrics": {"views": 0, "duration_sec": 0},
    },
]

# Quick single-record lookup dict keyed by ID
records_by_id = {item["id"]: item for item in records}
#GET POST PUT DELETE

@api.get('/')
def index():
  return {"message":"hello there"}

@api.get("/records/tags")
def get_tags():
    unique_tags = sorted({tag for item in records for tag in item["tags"]})
    return {"tags": unique_tags}

@api.get('/records')
def get_records(first_n: int =None):
  if first_n:
    return records[:first_n]
  else:
    return records

@api.post("/records", status_code=201)
def create_records(payload: dict):
    next_id = max((item["id"] for item in records), default=100) + 1
    new_record = {
        "id": next_id,
        "title": payload["title"],
        "owner": payload["owner"],
        "priority": payload.get("priority", "medium"),
        "completed": payload.get("completed", False),
        "tags": payload.get("tags", []),
        "metrics": payload.get("metrics", {"views": 0, "duration_sec": 0}),
    }
    records.append(new_record)
    records_by_id[next_id] = new_record
    return new_record

@api.put("/records/{record_id}")
def update_record(record_id: int, updated_records: dict):
    for record in records:
        if record["id"] == record_id:
            if "title" in updated_records:
                record["title"] = updated_records["title"]
            if "owner" in updated_records:
                record["owner"] = updated_records["owner"]
            if "priority" in updated_records:
                record["priority"] = updated_records["priority"]
            if "completed" in updated_records:
                record["completed"] = updated_records["completed"]
            if "tags" in updated_records:
                record["tags"] = updated_records["tags"]
            if "metrics" in updated_records:
                record["metrics"] = updated_records["metrics"]
            records_by_id[record_id] = record
            return record
    raise HTTPException(status_code=404, detail="record not found")

@api.delete("/records/{record_id}")
def delete_record(record_id:int):
  for record in records:
    if record["id"] == record_id:
      records.remove(record)
      return None
    raise HTTPException(status_code=404, detail="record not found")
  
