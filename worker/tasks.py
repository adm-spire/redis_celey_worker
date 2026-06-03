from PIL import Image

from worker.celery_app import celery_app

from app.database import SessionLocal

from app.models.task import Task

from datetime import datetime


def process_grayscale(
    input_path,
    output_path
):
    img = Image.open(input_path)

    img = img.convert("L")

    img.save(output_path)


def process_thumbnail(
    input_path,
    output_path
):
    img = Image.open(input_path)

    img.thumbnail((200, 200))

    img.save(output_path)


def process_resize(
    input_path,
    output_path
):
    img = Image.open(input_path)

    img = img.resize((800, 800))

    img.save(output_path)


@celery_app.task
def process_image(task_id):

    db = SessionLocal()

    task = (
        db.query(Task)
        .filter(Task.id == task_id)
        .first()
    )

    if not task:
        return

    task.status = "RUNNING"

    db.commit()

    output_path = (
        task.input_path
        .replace("uploads", "outputs")
    )

    try:

        process_grayscale(
            task.input_path,
            output_path
        )

        task.status = "SUCCESS"

        task.output_path = output_path

        db.commit()

    except Exception as e:

        task.status = "FAILED"

        task.error_message = str(e)

        db.commit()

    finally:

        db.close()