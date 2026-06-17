from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from services.video_to_frames import video_to_frames
from services.frames_to_pdf import frames_to_pdf
from services.review_sentiment_service import predict_review_sentiment

from schemas.video_schema import VideoRequest
from schemas.review_schema import ReviewRequest

app = FastAPI()


# =========================
# Health Check
# =========================

@app.get("/health")
def health():

    return {
        "status": "ok"
    }

# =========================
# Video → PDF API
# =========================

@app.post("/process-video")
def process_video(
    request: VideoRequest
):

    try:

        video_to_frames(
            request.video_path,
            request.frames_dir
        )

        frames_to_pdf(
            request.frames_dir,
            request.pdf_path
        )

        return {
            "success": True,
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
# =========================
# Review Sentiment API
# =========================
@app.post("/predict-review-sentiment")
def predict_sentiment(request: ReviewRequest):

    try:

        sentiment = predict_review_sentiment(request.review)

        return {
            "review": request.review,
            "sentiment": sentiment
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )