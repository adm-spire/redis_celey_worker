from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.task import Task

from app.services.image_service import (
    save_uploaded_file
)
from worker.tasks import process_image
from fastapi.responses import FileResponse
from fastapi import HTTPException
router = APIRouter()

@router.post("/")
async def upload_image(
    operation: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    path = await save_uploaded_file(file)

    task = Task(
        operation=operation,
        input_path=path,
        status="PENDING"
    )

    db.add(task)
    db.commit()
    db.refresh(task)
    process_image.delay(task.id)

    return {
        "task_id": task.id,
        "status": task.status
    }

@router.get("/download/{task_id}")
def download_image(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    if task.status != "SUCCESS":
        raise HTTPException(
            status_code=400,
            detail="Task not finished"
        )

    return FileResponse(
        task.output_path
    )