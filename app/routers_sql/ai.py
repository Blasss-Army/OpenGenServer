from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import List
from fastapi.responses import StreamingResponse
from sse_starlette.sse import EventSourceResponse
from ..services_ia.nlp_gen import generate_once, stream_generate
from ..services_ia.nlp_embed import embed


router = APIRouter(prefix="/ai", tags=["ai"]) # planta AI


# ---- Schemas ----
class GenerateRequest(BaseModel):
    prompt: str = Field(..., examples=["Hola, escribe una frase corta..."])
    max_new_tokens: int = Field(64, ge=1, le=256)


class GenerateResponse(BaseModel):
    output: str


class EmbedRequest(BaseModel):
    texts: List[str]


class EmbedResponse(BaseModel):
    vectors: List[List[float]]


# ---- Endpoints sin streaming ----
@router.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    text = generate_once(req.prompt, req.max_new_tokens)
    return {"output": text}


@router.post("/embed", response_model=EmbedResponse)
def embed_texts(req: EmbedRequest):
    vecs = embed(req.texts)
    return {"vectors": vecs}


# ---- Streaming por SSE ----
@router.post("/generate/stream")
def generate_stream(req: GenerateRequest):
    streamer = stream_generate(req.prompt, req.max_new_tokens)

    def _event_generator():
        for chunk in streamer:
            yield {"event": "token", "data": chunk}
        yield {"event": "end", "data": ""}


    return EventSourceResponse(_event_generator())


# ---- (Opcional) Streaming por chunks HTTP sin SSE ----
@router.post("/generate/stream-chunks")
def generate_stream_chunks(req: GenerateRequest):
    streamer = stream_generate(req.prompt, req.max_new_tokens)
    def _iter():
        for chunk in streamer:
            yield chunk
    return StreamingResponse(_iter(), media_type="text/plain")