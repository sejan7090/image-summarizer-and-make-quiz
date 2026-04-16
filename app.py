import streamlit as st
from PIL import Image

from api_calling import note_generator, audio_transcription, quiz_generator



st.title("Note Summary and Quiz Gennerator", anchor=False)
st.markdown("Upload Upto 3 images to generate note summary and Quizzes")

st.divider()




with st.sidebar:
    st.header("Controls")

    # Upload images
    images = st.file_uploader(
        "Uploads the photos of your note",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True,
    )
    len_images = len(images)
    if images:
        if len_images > 3:
            st.error("Upload at max 3 images")
        else:
            st.header("Your Uploaded Image")

            col = st.columns(len_images)

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    # difficulty
    selected_option = st.selectbox("Enter the difficulty of your quize",
                 ("Easy", "Medium", "Hard"),
                 index=None,
                  )
 

    pressed = st.button("Click the button to initiate AI", type="primary")

if pressed:

    if not images:
        st.error("You must Upload 1 image")

    if not selected_option:
        st.error("You must select a difficulty")

    
    if images and selected_option:
        
        pil_images = [Image.open(img) for img in images]
        # Note
        with st.container(border=True):
            st.subheader("Your Note", anchor=False)
            with st.spinner("AI is Writing note for you......"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)
        
        # Audio
        with st.container(border=True):
            st.subheader("Your Audio Transcription", anchor=False)
            with st.spinner("AI is generating  audio for you......"):


                #clearing the markdown

                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("`","")
                try:
                    audio_transcript = audio_transcription(generated_notes)
                    st.audio(audio_transcript)
                except Exception as E:
                    st.text(f"{E}. Try Again")
            
        # # Quiz
        with st.container(border=True):
            st.subheader(f"Quiz {selected_option} Difficulty", anchor=False)
            with st.spinner("AI is Writing quiz for you......"):
                generate_quiz = quiz_generator(pil_images, selected_option)
                st.markdown(generate_quiz)
