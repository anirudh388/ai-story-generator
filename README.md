# AI Story Generator from Images

## About the Project

AI Story Generator is a Python-based web application that generates stories from uploaded images. The idea behind this project is to make storytelling more interesting by using AI to understand images and create a story around them.

Users can upload multiple images, select a story genre, and generate a story based on the images. The generated story can also be converted into audio, so users can listen to it instead of just reading it.

## Live Demo

Try the project here:

[AI Story Generator](https://ai-story-generator-niih8k2agqk4auz3zqjri8.streamlit.app/)

## Features

- Upload multiple images to generate a story.
- Select different genres like Comedy, Thriller, Mystery, Adventure, Sci-Fi, Fairy Tale, and Morale.
- Generate stories using Google Gemini AI.
- Generate a connected story based on the uploaded images.
- Convert the generated story into audio.
- Listen to the story directly on the website.
- Download the generated story and audio.
- Simple and easy-to-use interface.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- Pillow (PIL)
- gTTS
- Python-dotenv

## How the Project Works

1. The user uploads one or more images.
2. A story genre is selected.
3. The uploaded images are processed and sent to Gemini AI.
4. Gemini analyzes the images and generates a story based on their content.
5. The story is displayed on the website.
6. The generated text is converted into audio using gTTS.
7. The user can listen to or download the story.

## Project Structure

```text
AI-Story-Generator/
│
├── app.py
├── story_generator.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## How to Run Locally

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_LINK
```

### 2. Open the Project Folder

```bash
cd AI-Story-Generator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install the Required Libraries

```bash
pip install -r requirements.txt
```

### 5. Set Up the API Key

Create a `.env` file in the project folder and add your Gemini API key:


API key can be generated from Google AI Studio:

https://aistudio.google.com/

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Future Improvements

- Add support for Hindi storytelling.
- Add more voice options.
- Allow users to control story length.
- Add an option to save generated stories.
- Improve the story generation experience.

## Author

**Anirudh Tyagi**

B.Tech – Computer Science and Data Science

---

This project was developed as a practical implementation of Python, Generative AI, image processing, and text-to-speech technology.
