from pydantic import BaseModel

class VideoRequest(BaseModel):
    video_path: str
    video_id: int
    base_name: str

    frames_dir: str
    pdf_path: str
