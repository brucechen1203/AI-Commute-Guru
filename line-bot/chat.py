from openai import OpenAI
import base64
from dotenv import load_dotenv
import os

load_dotenv()

qwq = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY'),
    base_url=os.getenv('OPENAI_BASE_URL'),
)

qwen_vl = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY'),
    base_url=os.getenv('OPENAI_VL_BASE_URL'),
)

def chat(prompt: str, system: str = None, history: list = None) -> tuple[str, list]:
    msg = {"role": "user", "content": prompt}
    if history is None:
        history = [msg]
        if system is not None:
            history.insert(0, {"role": "system", "content": system})
    else:
        history.append(msg)
    response = qwq.chat.completions.create(
        model="QwQ-32B",
        messages=history,
    )
    response = response.choices[0].message.content.split("</think>", 1)
    response = response[-1].strip() if len(response) > 1 else response[0].strip()
    history.append({"role": "assistant", "content": response})
    return response, history


def chat_vl(
    prompt: str,
    img: str | bytes | list[str | bytes] | None = None,
    system: str = None,
    history: list = None,
) -> tuple[str, list]:
    def process_img(img):
        if isinstance(img, bytes):
            return f"data:image/jpeg;base64,{base64.b64encode(img).decode('utf-8')}"
        elif img.startswith("http") or img.startswith("data:"):
            return img
        else:
            return f"data:image/jpeg;base64,{img}"

    if img is None:
        urls = None
    elif isinstance(img, list):
        urls = [process_img(i) for i in img]
    else:
        urls = [process_img(img)]
    msg = {
        "role": "user",
        "content": (
            [{"type": "text", "text": prompt}]
            + [{"type": "image_url", "image_url": {"url": url}} for url in urls]
            if urls is not None
            else prompt
        ),
    }
    if history is None:
        history = [msg]
        if system is not None:
            history.insert(0, {"role": "system", "content": system})
    else:
        history.append(msg)
    response = qwen_vl.chat.completions.create(
        model="Qwen2.5-VL-72B",
        messages=history,
    )
    response = response.choices[0].message.content.split("</think>", 1)
    response = response[1].strip() if len(response) > 1 else response[0].strip()
    history.append({"role": "assistant", "content": response})
    return response, history
