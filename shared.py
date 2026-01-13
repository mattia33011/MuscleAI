from google.adk.models.lite_llm import LiteLlm
import os
from dotenv import load_dotenv

def createLLM():
    load_dotenv()

    _apikey = os.getenv("APIKEY")
    _baseurl = os.getenv("BASEURL")

    if _apikey is None or _baseurl is None:
        raise EnvironmentError("APIKEY and BASEURL environments not provided")

    return LiteLlm(
                model="openrouter/xiaomi/mimo-v2-flash:free",
                api_key=_apikey,
                api_base=_baseurl
            )