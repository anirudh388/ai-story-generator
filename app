import streamlit as st
from aistorygenerator import generate_story_from_images, narrate_story
from PIL import Image
from io import BytesIO

st.set_page_config(
    page_title="AI Story Generator",
    page_icon="📖",
    layout="wide"
)

st.title("📖 AI Story Generator from Images")

st.markdown(
    "Upload 1 to 10 images, choose a story style, "
    "and let AI write and narrate a story for you."
)

with st.sidebar:

    st.header("Controls")

    uploaded_files = st.file_uploader(
        "Upload your images",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True
    )

    story_style = st.selectbox(
        "Choose a story style",
        [
            "Comedy",
            "Thriller",
            "Fairy Tale",
            "Sci-Fi",
            "Mystery",
            "Adventure",
            "Morale"
        ]
    )

    generate_button = st.button(
        "Generate Story and Narration",
        type="primary"
    )


if generate_button:

    if not uploaded_files:

        st.warning("Please upload at least one image.")

    elif len(uploaded_files) > 10:

        st.warning("Please upload a maximum of 10 images.")

    else:

        try:

            pil_images = []

            for uploaded_file in uploaded_files:

                image = Image.open(uploaded_file).convert("RGB")

                buffer = BytesIO()

                image.save(buffer, format="JPEG")

                buffer.seek(0)

                pil_images.append(buffer)

            st.subheader("Your Visual Inspiration")

            cols = st.columns(min(len(pil_images), 4))

            for i, image_buffer in enumerate(pil_images):

                image_buffer.seek(0)

                with cols[i % len(cols)]:

                    st.image(
                        Image.open(image_buffer),
                        caption=f"Image {i + 1}",
                        use_container_width=True
                    )

            with st.spinner("AI is writing your story..."):

                story = generate_story_from_images(
                    pil_images,
                    story_style
                )

            if story.startswith("Error"):

                st.error(story)

            else:

                st.subheader(f"Your {story_style} Story")

                st.markdown(story)

                st.download_button(
                    "Download Story",
                    data=story,
                    file_name="story.txt",
                    mime="text/plain"
                )

                with st.spinner("Generating voice narration..."):

                    audio_file = narrate_story(story)

                if audio_file:

                    st.subheader("Listen to Your Story")

                    st.audio(
                        audio_file,
                        format="audio/mp3"
                    )

                    st.download_button(
                        "Download Audio",
                        data=audio_file.getvalue(),
                        file_name="story.mp3",
                        mime="audio/mpeg"
                    )

                else:

                    st.warning("Story generated, but audio generation failed.")

        except Exception as e:

            st.error(f"Application error: {e}")
