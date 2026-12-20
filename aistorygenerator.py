import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from gtts import gTTS
from io import BytesIO

load_dotenv()


def create_advanced_prompt(style):
    prompt = f"""
    You are a friendly and engaging storyteller.

    Your task is to create one single story connecting
    all the uploaded images in the given order.

    Story Genre: {style}

    Instructions:
    1. Write in simple and modern English.
    2. Connect all images into one narrative.
    3. Include important details from every image.
    4. Use Indian names, characters and places only.
    5. Make the story engaging and creative.
    6. Write between 4 and 5 paragraphs.

    Output:
    Start with a clear story title.
    """

    if style == "Morale":
        prompt += "\nAdd [MORAL]: followed by a one-sentence moral."

    elif style == "Mystery":
        prompt += "\nAdd [SOLUTION]: reveal the culprit and key clue."

    elif style == "Thriller":
        prompt += "\nAdd [TWIST]: reveal a shocking final twist."

    return prompt


def generate_story_from_images(images, style):
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return "Error generating story: GOOGLE_API_KEY is not set. Add it to .env or your environment."

    if not images:
        return "Error generating story: Please provide at least one image."

    try:
        image_parts = []

        for image in images:
            image_parts.append(
                types.Part.from_bytes(
                    mime_type="image/jpeg",
                    data=image.getvalue()
                )
            )

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                create_advanced_prompt(style),
                *image_parts
            ]
        )

        if not response.text:
            return "Error generating story: The model returned an empty response."
        return response.text

    except Exception as e:
        return f"Error generating story: {str(e)}"


def narrate_story(story_text):
    try:
        audio_fp = BytesIO()

        tts = gTTS(
            text=story_text,
            lang="en",
            slow=False
        )

        tts.write_to_fp(audio_fp)

        audio_fp.seek(0)

        return audio_fp

    except Exception as e:
        print(f"Audio generation failed: {e}")

        return None