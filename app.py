import streamlit as st
from aistorygenerator import generate_story_from_images, narrate_story
from PIL import Image
from io import BytesIO

# Page Configuration
st.set_page_config(
    page_title="AI Story Generator",
    page_icon="📖",
    layout="wide"
)

# Main Header
st.title("📖 AI Story Generator from Images")

st.markdown(
    "Upload your images, choose a story style, "
    "and let AI create a story with voice narration."
)

st.divider()

# Sidebar Controls
with st.sidebar:

    st.header("🎛️ Story Controls")

    uploaded_files = st.file_uploader(
        "Upload your images",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True,
        help="Upload between 1 and 10 images."
    )

    story_style = st.selectbox(
        "Choose a story genre",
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
        "✨ Generate Story",
        type="primary",
        use_container_width=True
    )

    st.caption("Maximum 10 images per story.")

# Story Generation
if generate_button:

    if not uploaded_files:
        st.warning("Please upload at least one image.")

    elif len(uploaded_files) > 10:
        st.warning("Please upload a maximum of 10 images.")

    else:

        try:

            pil_images = []

            # Process Images
            for uploaded_file in uploaded_files:

                image = Image.open(uploaded_file).convert("RGB")

                buffer = BytesIO()
                image.save(buffer, format="JPEG")
                buffer.seek(0)

                pil_images.append(buffer)

            # Display Images
            st.subheader("🖼️ Your Visual Inspiration")

            cols = st.columns(min(len(pil_images), 4))

            for i, image_buffer in enumerate(pil_images):

                image_buffer.seek(0)

                with cols[i % len(cols)]:

                    st.image(
                        Image.open(image_buffer),
                        caption=f"Image {i + 1}",
                        use_container_width=True
                    )

            st.divider()

            # Generate Story
            with st.spinner("🤖 AI is creating your story..."):

                story = generate_story_from_images(
                    pil_images,
                    story_style
                )

            if not story or story.startswith("Error"):

                st.error(story or "Story generation failed.")

            else:

                st.subheader(f"📖 Your {story_style} Story")

                st.markdown(story)

                # Download Story
                st.download_button(
                    label="📥 Download Story",
                    data=story,
                    file_name="generated_story.txt",
                    mime="text/plain",
                    use_container_width=True
                )

                st.divider()

                # Generate Audio
                with st.spinner("🎙️ Generating voice narration..."):

                    audio_file = narrate_story(story)

                if audio_file:

                    st.subheader("🔊 Listen to Your Story")

                    st.audio(
                        audio_file,
                        format="audio/mp3"
                    )

                    st.download_button(
                        label="📥 Download Audio",
                        data=audio_file.getvalue(),
                        file_name="story_narration.mp3",
                        mime="audio/mpeg",
                        use_container_width=True
                    )

                else:

                    st.warning(
                        "Story generated successfully, "
                        "but audio narration could not be created."
                    )

        except Exception as e:

            st.error(f"Something went wrong: {e}")

# Footer
st.divider()

st.caption(
    "AI Story Generator | Built with Python, Streamlit, "
    "Generative AI and Text-to-Speech"
)
