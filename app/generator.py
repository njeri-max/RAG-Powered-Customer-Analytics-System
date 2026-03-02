from transformers import pipeline
from app.config import settings

_generator = None

def get_generator():
    global _generator
    if _generator is None:
        _generator = pipeline('text-generation', model=settings.generator_model, device=-1)
    return _generator


def generate(prompt: str, max_new_tokens: int = 128):
    gen = get_generator()
    out = gen(prompt, max_new_tokens=max_new_tokens, do_sample=False)
    return out[0]['generated_text']
