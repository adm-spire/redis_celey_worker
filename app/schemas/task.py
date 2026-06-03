from pydantic import BaseModel


class TaskResponse(BaseModel):

    id: int
    status: str

    class Config:
        from_attributes = True

class TaskDetail(BaseModel):

    id: int
    status: str
    operation: str

    input_path: str

    output_path: str | None

    error_message: str | None

    class Config:
        from_attributes = True