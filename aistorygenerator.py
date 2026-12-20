import os
import base64
import streamlit as st
from groq import Groq
from gtts import gTTS
from io import BytesIO

MODEL = "qwen/qwen3.8-27b"


def get_groq_client():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        try:
            api_key = st.secrets["GROQ_API_KEY"]
        except Exception:
            raise ValueError(
                "GROQ_API_KEY missing. Add it in Streamlit Secrets."
            )

    return Groq(api_key=api_key)


def generate_story_from_images(images, story_style):

    try:
        client = get_groq_client()
        image_descriptions = []

        # Process maximum 3 images per request
        for start in range(0, len(images), 3):

            batch = images[start:start + 3]

            content = [{
                "type": "text",
                "text": (
                    "Briefly describe these images. "
                    "Mention important objects, people, "
                    "locations and activities. Keep the "
                    "description within 100 words."
                )
            }]

            for img in batch:
                img.seek(0)

                image_data = base64.b64encode(
                    img.read()
                ).decode("utf-8")

                content.append({
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}"
                    }
                })

            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": content
                    }
                ],
                max_completion_tokens=250
            )

            image_descriptions.append(
                response.choices[0].message.content
            )

        # Generate final story
        prompt = f"""
        Write a creative {story_style} story using
        the following image descriptions.

        Image descriptions:
        {' '.join(image_descriptions)}

        Requirements:
        1. Give the story an attractive title.
        2. Connect all images naturally.
        3. Make the story interesting.
        4. Use simple English.
        5. Keep the story around 250-350 words.
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_completion_tokens=600
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error generating story: {str(e)}"


def narrate_story(story):

    try:
        audio_file = BytesIO()

        tts = gTTS(
            text=story,
            lang="en",
            slow=False
        )

        tts.write_to_fp(audio_file)
        audio_file.seek(0)

        return audio_file

    except Exception as e:
        print("Narration error:", e)
        return None