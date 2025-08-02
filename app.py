import streamlit as st
import time
import streamlit.components.v1 as components
import base64

def get_base64_of_binary_file(file_path):
    with open(file_path, "rb") as file:
        data = file.read()
    return base64.b64encode(data).decode()

def set_jpeg_as_background(jpeg_file):
    bin_str = get_base64_of_binary_file(jpeg_file)
    page_bg_img = f'''
    <style>
    .stApp {{
        background-image: url("data:image/jpeg;base64,{bin_str}");
        background-size: cover;
        background-position: center;
    }}
    </style>
    '''
    st.markdown(page_bg_img, unsafe_allow_html=True)

def main():
    st.set_page_config(page_title="Time Me App", page_icon="⏱️", layout="centered")

    set_jpeg_as_background("bck.jpeg")  # Replace with your background image file
    


    st.title("⏱️ Timer App")
    st.write("### Welcome to the Time Me App!")

    # Initialize session state
    if "start_time" not in st.session_state:
        st.session_state.start_time = None
    if "timer_running" not in st.session_state:
        st.session_state.timer_running = False
    if "alert_intervals" not in st.session_state:
        st.session_state.alert_intervals = set()
    if "last_elapsed" not in st.session_state:
        st.session_state.last_elapsed = 0.0

    # Start Timer
    if st.button("Start Timer"):
        st.session_state.start_time = time.time()
        st.session_state.timer_running = True
        st.session_state.alert_intervals = set()
        st.session_state.last_elapsed = 0.0

    # Stop Timer
    if st.button("Stop Timer"):
        if st.session_state.start_time:
            st.session_state.last_elapsed = time.time() - st.session_state.start_time
        st.session_state.timer_running = False
        st.session_state.start_time = None
        st.write(f"⏹️ Timer stopped. Total elapsed time: {st.session_state.last_elapsed:.2f} seconds.")

    # Timer logic
    if st.session_state.timer_running and st.session_state.start_time:
        elapsed = time.time() - st.session_state.start_time
        st.metric("Elapsed Time", f"{elapsed:.2f} seconds")

        # Check every 10 seconds
        interval = int(elapsed // 10) * 10
        if interval >= 10:
            st.session_state.alert_intervals.add(interval)

            sound_url = "voice30sec.m4a"  # Replace with correct path or URL

            components.html(
                f"""
                <audio autoplay>
                    <source src="{sound_url}" type="audio/mp4">
                    Your browser does not support the audio element.
                </audio>
                <script>alert("It's been {interval} seconds! Time to take a break!");</script>
                """,
                height=0,
            )

        time.sleep(0.01)
        st.rerun()

    elif not st.session_state.timer_running and st.session_state.last_elapsed > 0:
        st.metric("Last Elapsed Time", f"{st.session_state.last_elapsed:.2f} seconds")


if __name__ == "__main__":
    main()
