from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import urllib.request
import google.generativeai as genai
import uuid

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows requests from specified origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods, including OPTIONS
    allow_headers=["*"],  # Allows all headers
)

# Configure the Google Generative AI client with the API key
#genai.configure(api_key="AIzaSyAg9fJsy-YAtYeexazp5Y8POapyRBv17Rw")
genai.configure(api_key="AIzaSyAhJuWKg-kznuLQv8xA3tYhaHHCwCmpoMA")
class VideoSummaryRequest(BaseModel):
    video_url: str  # URL of the video file
    prompt: str = "This video is a recording of a video call or conference. Summarize only the spoken conversation in the correct chronological order, explaining what each participant says and discusses. Do not describe the visuals, participant appearances, screen layout, or any other non-verbal elements. Focus strictly on the dialogue and ensure there is no extraneous text or commentary in the response. dont say certainly or any thing just say the summary"



@app.post("/generate_summary")
async def generate_summary(request: VideoSummaryRequest):
    # Generate a unique filename to save the video locally
    temp_video_path = r"C:\Users\Kaushal\Desktop\vid-2\api\temp\vid.mp4"
    print(request.video_url)
    os.makedirs(os.path.dirname(temp_video_path), exist_ok=True)

    try:
        # Download the video from the provided URL
        urllib.request.urlretrieve(request.video_url, temp_video_path)
        
        # Upload the downloaded video to Google Generative AI
        uploaded_video = genai.upload_file(path=temp_video_path)
        
        # Initialize the generative model
        model = genai.GenerativeModel(model_name="gemini-1.5-pro")
        prompt="This video is a recording of a video call or conference. Summarize only the spoken conversation in the correct chronological order, explaining what each participant says and discusses. Do not describe the visuals, participant appearances, screen layout, or any other non-verbal elements. Focus strictly on the dialogue and ensure there is no extraneous text or commentary in the response. dont say certainly or any thing just say the summary"
        response = model.generate_content(
            [
                prompt,
                uploaded_video
            ]
           
        )
        
        # Clean up the temporary video file
        os.remove(temp_video_path)
        print(response.text)
        # Return the summary text in JSON format
        return {"summary": response.text}
    
    except Exception as e:
        # Clean up in case of an error
        if os.path.exists(temp_video_path):
            os.remove(temp_video_path)
        print(e)
        # Return error message
        raise HTTPException(status_code=500, detail=str(e))

