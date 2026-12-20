import os
import base64
from io import BytesIO

from groq import Groq
from dotenv import load_dotenv
from PIL import Image


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)


def image_to_base64(image):
    """
    Convert uploaded image into base64 format
    """

    if isinstance(image, Image.Image):
        pil_image = image
    else:
        pil_image = Image.open(image)

    pil_image = pil_image.convert("RGB")

    buffer = BytesIO()

    pil_image.save(buffer, format="JPEG")

    image_data = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    return image_data


def generate_story(images, genre):

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. Please configure your API key."
        )

    image_descriptions = []

    # Analyze uploaded images one by one
    for index, image in enumerate(images):

        base64_image = image_to_base64(image)

        response = client.chat.completions.create(

            model="qwen/qwen3.8-27b",

            messages=[
                {
                    "role": "user",

                    "content": [
                        {
                            "type": "text",

                            "text": (
                                f"Analyze image {index + 1}. "
                                "Describe the objects, people, "
                                "environment, actions and mood "
                                "visible in the image. "
                                "Keep the description concise."
                            )
                        },

                        {
                            "type": "image_url",

                            "image_url": {
                                "url": (
                                    "data:image/jpeg;base64,"
                                    + base64_image
                                )
                            }
                        }
                    ]
                }
            ],

            max_completion_tokens=500
        )

        description = response.choices[0].message.content

        image_descriptions.append(description)

    # Generate a connected story from image descriptions
    prompt = f"""
    You are a creative storyteller.

    Generate an interesting story based on the
    following image descriptions.

    Genre: {genre}

    Image descriptions:
    {image_descriptions}

    Instructions:

    1. Write a connected story of 4 to 5 paragraphs.
    2. Use simple and engaging English.
    3. Include Indian names and locations naturally.
    4. Make sure the story follows the selected genre.
    5. Connect all the images meaningfully.
    6. Avoid describing images separately.
    7. Make the story creative and entertaining.
    """

    story_response = client.chat.completions.create(

        model="qwen/qwen3.8-27b",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.8,

        max_completion_tokens=1500
    )

    story = story_response.choices[0].message.content

    return story
