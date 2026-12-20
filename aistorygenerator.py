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
            raise ValueError("GROQ_API_KEY is missing. Add it in Streamlit Secrets.")

    return Groq(api_key=api_key)


def generate_story_from_images(images, story_style):

    try:
        client = get_groq_client()

        image_descriptions = []

        for start in range(0, len(images), 3):

            batch = images[start:start + 3]
            content = [{
                "type": "text",
                "text": "Describe these images in detail. Identify people, objects, locations and actions."
            }]

            for img in batch:
                img.seek(0)
                image_data = base64.b64encode(img.read()).decode("utf-8")

                content.append({
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}"
                    }
                })

            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": content}],
                max_completion_tokens=1000
            )

            image_descriptions.append(
                response.choices[0].message.content
            )

        prompt = f"""
        Create an interesting {story_style} story using these
        image descriptions:

        {' '.join(image_descriptions)}

        Requirements:
        - Give the story a suitable title.
        - Connect all images into one story.
        - Make it creative and engaging.
        - Use simple English.
        """

        response = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_completion_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error generating story: {str(e)}"


def narrate_story(story):

    try:
        audio = BytesIO()

        tts = gTTS(text=story, lang="en")
        tts.write_to_fp(audio)

        audio.seek(0)

        return audio

    except Exception as e:
        print("Narration error:", e)
        return None