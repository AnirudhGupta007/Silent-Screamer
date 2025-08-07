import os
from dotenv import load_dotenv
import requests
import time
from PIL import Image, ImageEnhance
from io import BytesIO

load_dotenv()

API_KEY = os.getenv('LEONARDO_API_KEY') 
BASE_URL = os.getenv('LEONARDO_URL') 
MODEL_ID = os.getenv('LEONARDO_MODEL_ID')

def generate_image(prompt):
    HEADERS = {
        "accept": "application/json",
        "authorization": f"Bearer {API_KEY}",
        "content-type": "application/json"
    }

    subprompt = f"Generate an ANIME like animated image:"
    image_prompt = f"{subprompt}.{prompt}"  

    payload = {
        "modelId": MODEL_ID,
        "contrast": 3.5,
        "prompt": image_prompt,
        "num_images": 1,
        "width": 512,
        "height": 512,
        "ultra": True,
        "enhancePrompt": False
    }

    try:
        response = requests.post(BASE_URL, headers=HEADERS, json=payload)
        if response.status_code != 200:
            raise Exception("Failed to initiate generation")

        data = response.json()
        generation_id = data["sdGenerationJob"]["generationId"]
    except Exception:
        return {
            "status": "error",
            "error": "TimeoutError",
            "message": "Image generation could not be started or parsed.",
            "status_code": 504
        }

    status_url = f"https://cloud.leonardo.ai/api/rest/v1/generations/{generation_id}"
    for _ in range(40):
        time.sleep(3)
        try:
            status_response = requests.get(status_url, headers=HEADERS)
            if status_response.status_code != 200:
                continue

            status_data = status_response.json()
            status = status_data["generations_by_pk"]["status"]

            if status == "COMPLETE":
                images = status_data["generations_by_pk"].get("generated_images", [])
                if not images:
                    break  # handle as timeout below

                image_url = images[0]["url"]

                os.makedirs("Generated_Images", exist_ok=True)
                os.makedirs("thumbnails", exist_ok=True)

                image_name = f"{int(time.time())}_ai_image"
                image_path = f"Generated_Images/{image_name}.png"
                thumbnail_path = f"thumbnails/{image_name}.png"

                img_response = requests.get(image_url)
                base_image = Image.open(BytesIO(img_response.content)).convert("RGBA")

                watermark = Image.open("/home/itm/Desktop/silent-screamer/Watermark/ss_watermark.png").convert("RGBA")
                logo_width = int(base_image.width * 0.11)
                watermark = watermark.resize((logo_width, int(logo_width * watermark.height / watermark.width)))

                alpha = watermark.split()[3]
                alpha = ImageEnhance.Brightness(alpha).enhance(1.0)
                watermark.putalpha(alpha)

                position = (base_image.width - watermark.width - 8, base_image.height - watermark.height - 8)
                base_image.paste(watermark, position, watermark)

                base_image.save(image_path)

                thumbnail = base_image.copy()
                thumbnail.thumbnail((128, 128))
                thumbnail.save(thumbnail_path)

                return {
                    "status": "success",
                    "generation_id": generation_id,
                    "image_path": image_path,
                    "thumbnail_path": thumbnail_path,
                    "image_name": image_name + ".png",
                    "thumbnail_name": image_name + ".png"
                }

            elif status == "FAILED":
                break

        except Exception:
            continue

    # Timeout or any kind of failure
    return {
        "status": "error",
        "generation_id": generation_id,
        "error": "TimeoutError",
        "message": "Image generation took too long or did not complete successfully.",
        "status_code": 504
    }
