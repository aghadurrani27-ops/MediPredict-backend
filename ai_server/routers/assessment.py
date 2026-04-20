from config.db import assessments_collection
from fastapi import APIRouter, HTTPException, Depends
from models.assessment import AssessmentSubmitRequest, AssessmentResponse
from services.assessment_service import predict_health_risks 
from utils.security import verify_token
import datetime

router = APIRouter()

@router.post("/submit", response_model=AssessmentResponse)
async def submit_assessment(data: AssessmentSubmitRequest, current_user_id: str = Depends(verify_token)):
    try:
        # Pass the full data object instead of basic_info and symptoms
        ml_results = predict_health_risks(data)

        # Save assessment to database for future reference by the plan generator
        assessment_doc = {
            "user_id": current_user_id, # Ensure the ID matches the logged-in user
            "timestamp": datetime.datetime.utcnow(),
            "results": ml_results,
            "symptoms": data.symptoms
        }
        await assessments_collection.insert_one(assessment_doc)

        return AssessmentResponse(
            status="success",
            message="Comprehensive health assessment completed.",
            user_id=current_user_id,
            results=ml_results # Sending back Heart, Diabetes, Kidney, and Health Score
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"ML Prediction Error: {str(e)}")