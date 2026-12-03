from enum import IntEnum
from typing import List, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

api = FastAPI()


class Priority(IntEnum):
    HIGH = 1
    MEDIUM = 2
    LOW = 3


class Metrics(BaseModel):
    views: int = Field(default=0, ge=0, description="Total views")
    duration_sec: int = Field(default=0, ge=0, description="Duration in seconds")


class RecordBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=512, description="Title of the record")
    owner: str = Field(..., min_length=1, max_length=100, description="Owner of the record")
    priority: Priority = Field(default=Priority.MEDIUM, description="Priority level (1=High, 2=Medium, 3=Low)")
    completed: bool = Field(default=False, description="Completion status")
    tags: List[str] = Field(default_factory=list, description="List of tags")
    metrics: Metrics = Field(default_factory=Metrics, description="Engagement metrics")


class RecordCreate(RecordBase):
    pass


class Record(RecordBase):
    id: int = Field(..., description="Unique record ID")


class RecordUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=512, description="Title of the record")
    owner: Optional[str] = Field(None, min_length=1, max_length=100, description="Owner of the record")
    priority: Optional[Priority] = Field(None, description="Priority level (1=High, 2=Medium, 3=Low)")
    completed: Optional[bool] = Field(None, description="Completion status")
    tags: Optional[List[str]] = Field(None, description="List of tags")
    metrics: Optional[Metrics] = Field(None, description="Engagement metrics")


records: List[dict] = [
    {
        "id": 101,
        "title": "Edit intro reel",
        "owner": "AERIS",
        "priority": Priority.HIGH,
        "completed": False,
        "tags": ["video", "reels", "client"],
        "metrics": {"views": 12400, "duration_sec": 45},
    },
    {
        "id": 102,
        "title": "Build Pydantic extractor",
        "owner": "Kamlesh",
        "priority": Priority.MEDIUM,
        "completed": True,
        "tags": ["python", "ai", "groq"],
        "metrics": {"views": 0, "duration_sec": 0},
    },
    {
        "id": 103,
        "title": "Review Thermodynamics notes",
        "owner": "Kamlesh",
        "priority": Priority.LOW,
        "completed": False,
        "tags": ["study", "mme"],
        "metrics": {"views": 0, "duration_sec": 0},
    },
]

records_by_id: dict[int, dict] = {item["id"]: item for item in records}


@api.get("/")
def index():
    return {"message": "hello there"}


@api.get("/records/tags")
def get_tags():
    unique_tags = sorted({tag for item in records for tag in item["tags"]})
    return {"tags": unique_tags}


@api.get("/records", response_model=List[Record])
def get_records(first_n: Optional[int] = None):
    if first_n is not None:
        return records[:first_n]
    return records


@api.get("/records/{record_id}", response_model=Record)
def get_record(record_id: int):
    record = records_by_id.get(record_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


@api.post("/records", response_model=Record, status_code=201)
def create_record(payload: RecordCreate):
    next_id = max((item["id"] for item in records), default=100) + 1
    new_record = {
        "id": next_id,
        **payload.model_dump(),
    }
    records.append(new_record)
    records_by_id[next_id] = new_record
    return new_record


@api.put("/records/{record_id}", response_model=Record)
def update_record(record_id: int, updated_record: RecordUpdate):
    record = records_by_id.get(record_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")

    updates = updated_record.model_dump(exclude_unset=True)
    for key, value in updates.items():
        record[key] = value

    return record


@api.delete("/records/{record_id}")
def delete_record(record_id: int):
    record = records_by_id.pop(record_id, None)
    if record is None:
        raise HTTPException(status_code=404, detail="Record not found")

    records[:] = [item for item in records if item["id"] != record_id]
    return {"deleted": True, "id": record_id}