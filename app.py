
import os
from fastapi import FastAPI, APIRouter, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import lib.t2s as t2s

# --- CONFIGURATION & APP INITIALIZATION ---
static_dir = os.path.abspath('lib/audios') 
vAPI = "/v1" # Used as the APIRouter prefix


# --- FastAPI Initialization ---
app = FastAPI(
    title="Robot audios server",
    description="Robot audios backend using FastAPI."
)

# --- CORS Middlewares ---
# Allows all origins, methods, and headers, matching the original Flask CORS setup.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    #allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# --- Static Files ---
# Mounts the static directory to be served under the '/static' path.
app.mount("/static", StaticFiles(directory=static_dir), name="static")

# --- APIRouter for /v1 prefix ---
router = APIRouter(prefix=vAPI, tags=["Face Server"])

# ----- AUDIO CRUD ENDPOINTS -----
# *** Create/Post Audio ***
@router.post("/audio")
def post_audio(data:dict):
    """
    Create an audio from dict
    """
    response = t2s.createAudio(data)
    if response:
        return {"Status":True, "Description":"Audio file created/overwritten."}
    else:
        return {"Status":False, "Description":"Failed to create audio file. key missing or invalid?"}

@router.get('/play/{audio_file}')
def play(audio_file: str):
    ##ToDo:Validate file existence
    return t2s.playAudio(audio_file)


# ----- REGISTER ROUTER -----
# Add the router's routes to the main application
app.include_router(router)

#uvicorn app:app --host 0.0.0.0 --port 9021


