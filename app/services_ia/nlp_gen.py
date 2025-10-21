from functools import lru_cache
from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer
import torch
from threading import Thread


MODEL_ID = "sshleifer/tiny-gpt2" # muy pequeño, ideal para demo


@lru_cache(maxsize=1)
def _load_model():
    tok = AutoTokenizer.from_pretrained(MODEL_ID)
    model = AutoModelForCausalLM.from_pretrained(MODEL_ID)
    model.eval()
    return tok, model


def generate_once(prompt: str, max_new_tokens: int = 64) -> str:
    tok, model = _load_model()
    inputs = tok(prompt, return_tensors="pt")
    with torch.no_grad():
        out_ids = model.generate(**inputs, max_new_tokens=max_new_tokens)
    return tok.decode(out_ids[0], skip_special_tokens=True)


def stream_generate(prompt: str, max_new_tokens: int = 64):
    """Genera tokens en streaming (iterador) usando TextIteratorStreamer."""
    tok, model = _load_model()
    inputs = tok(prompt, return_tensors="pt")
    streamer = TextIteratorStreamer(tok, skip_prompt=True, skip_special_tokens=True)

    # Lanzamos generación en un hilo para ir consumiendo el streamer desde FastAPI
    def _run():
        model.generate(**inputs, max_new_tokens=max_new_tokens, streamer=streamer)


    thread = Thread(target=_run)
    thread.start()
    return streamer # iterable de fragments (strings)