
import streamlit as st
import requests

# =====================================================
# Page Config
# =====================================================

st.set_page_config(
    page_title="Medical AI",
    page_icon="🩺",
    layout="centered"
)

# =====================================================
# CSS
# =====================================================

st.markdown("""
<style>

.main{
    background-color:#f5f7fb;
}

.stButton>button{
    width:100%;
    height:50px;
    font-size:20px;
    border-radius:12px;
    background:#1976D2;
    color:white;
    border:none;
}

.stButton>button:hover{
    background:#1565C0;
}

.result-box{
    padding:20px;
    border-radius:15px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
    margin-top:20px;
}

.normal{
    background:#d4edda;
    color:#155724;
}

.pneumonia{
    background:#f8d7da;
    color:#721c24;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# Header
# =====================================================

st.title("🩺 Pneumonia Detection")

st.write(
    "Upload a Chest X-Ray image to detect Pneumonia."
)

st.divider()

# =====================================================
# Upload Image
# =====================================================

uploaded_file = st.file_uploader(
    "Choose a Chest X-Ray Image",
    type=["jpg","jpeg","png"]
)

# =====================================================
# Show Image
# =====================================================

if uploaded_file is not None:

    st.image(
        uploaded_file,
        caption="Uploaded Image",
        use_container_width=True
    )

st.divider()

# =====================================================
# Predict Button
# =====================================================

if st.button("🔍 Predict"):

    # ---------------------------------------------
    # Check Image
    # ---------------------------------------------

    if uploaded_file is None:

        st.warning("Please upload an image first.")

    else:

        # ---------------------------------------------
        # Prepare File
        # ---------------------------------------------

        files = {

            "file": (

                uploaded_file.name,

                uploaded_file.getvalue(),

                uploaded_file.type

            )

        }

        # ---------------------------------------------
        # Send Request
        # ---------------------------------------------

        with st.spinner("🧠 AI is analyzing the image..."):

            response = requests.post(

                "http://127.0.0.1:8000/predict-debug",

                files=files

            )

        # ---------------------------------------------
        # API Response
        # ---------------------------------------------

        if response.status_code == 200:

            result = response.json()

            st.divider()

            # -----------------------------------------
            # Prediction Card
            # -----------------------------------------

            if result["prediction"] == "NORMAL":

                st.markdown(
                    f"""
                    <div class="result-box normal">

                    ✅ NORMAL

                    <br><br>

                    Confidence : {result['confidence']} %

                    </div>
                    """,
                    unsafe_allow_html=True
                )

            else:

                st.markdown(
                    f"""
                    <div class="result-box pneumonia">

                    ❌ PNEUMONIA

                    <br><br>

                    Confidence : {result['confidence']} %

                    </div>
                    """,
                    unsafe_allow_html=True
                )

            st.divider()
            
            # -----------------------------------------
            # Probabilities
            # -----------------------------------------

            st.subheader("📊 Prediction Probabilities")

            st.write("🟢 NORMAL")

            st.progress(result["normal_probability"] / 100)

            st.write(f"{result['normal_probability']} %")

            st.write("🔴 PNEUMONIA")

            st.progress(result["pneumonia_probability"] / 100)

            st.write(f"{result['pneumonia_probability']} %")

        else:

            st.error(
                f"API Error : {response.status_code}"
            )

# =====================================================
# Footer
# =====================================================

st.divider()

st.caption(
    "Medical AI • Powered by TensorFlow, FastAPI and Streamlit"
)