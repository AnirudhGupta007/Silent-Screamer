import asyncio
from hume import AsyncHumeClient
from hume.expression_measurement.stream import Config
from hume.expression_measurement.stream.socket_client import StreamConnectOptions
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("HUME_API_KEY")

async def get_audio_emotions(file_name: str):
    try:
        client = AsyncHumeClient(api_key=api_key)
        audio_path = "Screams/" + file_name
        model_config = Config(burst={})
        stream_options = StreamConnectOptions(config=model_config)

        async with client.expression_measurement.stream.connect(options=stream_options) as socket:
            result = await socket.send_file(audio_path)

            if not hasattr(result, "burst") or not result.burst or not result.burst.predictions:
                raise Exception("Invalid or empty response")

            emotions = result.burst.predictions[0].emotions
            top_3 = sorted(emotions, key=lambda x: x.score, reverse=True)[:3]
            return {e.name: round(e.score * 100, 2) for e in top_3}

    except Exception:
       
        raise Exception("No predictions returned from Hume API.")
