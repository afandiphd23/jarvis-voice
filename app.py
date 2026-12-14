import io
import edge_tts
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

app = FastAPI(title="JARVIS Voice Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

VOICES = {
    "osman": "ms-MY-OsmanNeural",
    "yasmin": "ms-MY-YasminNeural",
    "ryan": "en-GB-RyanNeural",
    "sonia": "en-GB-SoniaNeural",
    "libby": "en-GB-LibbyNeural",
    "guy": "en-US-GuyNeural",
    "aria": "en-US-AriaNeural",
    "christopher": "en-US-ChristopherNeural",
    "ardi": "id-ID-ArdiNeural",
    "gadis": "id-ID-GadisNeural",
    "jenny": "en-US-JennyNeural",
    "eric": "en-US-EricNeural",
    "thomas": "en-GB-ThomasNeural",
    "natasha": "en-AU-NatashaNeural",
    "william": "en-AU-WilliamNeural",
}


class TTSRequest(BaseModel):
    text: str
    voice: str = "osman"
    rate: str = "-6%"
    pitch: str = "-10Hz"


@app.get("/health")
def health():
    return {"status": "ok", "service": "jarvis-voice", "voices": list(VOICES.keys())}


@app.post("/tts")
async def tts(req: TTSRequest):
    text = (req.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="text is empty")
    if len(text) > 800:
        text = text[:800]
    voice = VOICES.get(req.voice.lower(), req.voice)
    communicate = edge_tts.Communicate(text, voice, rate=req.rate, pitch=req.pitch)
    buf = io.BytesIO()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            buf.write(chunk["data"])
    buf.seek(0)
    if buf.getbuffer().nbytes == 0:
        raise HTTPException(status_code=502, detail="no audio produced")
    return StreamingResponse(buf, media_type="audio/mpeg")
