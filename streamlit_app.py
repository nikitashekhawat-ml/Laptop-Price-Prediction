import streamlit as st
import pandas as pd
import pickle

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

st.set_page_config(
    page_title="Laptop Price Predictor",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Laptop Price Predictor App")
st.write("Enter laptop specification")



brand = st.selectbox(
    "Brand",
    ['HP','Dell','Lenovo','Apple','Asus','Acer','MSI']
)

spec_rating = st.slider(
    "Specification Rating",
    60.0, 90.0, 75.0
)

processor = st.text_input(
    "Processor",
    "Core i5"
)

cpu = st.selectbox(
    "CPU",
    ["Intel", "AMD"]
)



ram = st.selectbox(
    "RAM (GB)",
        [2,4,8,16,32,64]
    )

ram_type = st.selectbox(
        "RAM Type",
        ["DDR4","DDR5","LPDDR4","LPDDR5"]
    )

rom = st.selectbox(
        "ROM (GB)",
        [128,256,512,1024,2048]
    )

rom_type = st.selectbox(
        "ROM Type",
        ["SSD","Hard-Disk"]
    )

gpu = st.selectbox(
        "GPU",
        ["Integrated","Intel Iris Xe Graphics",
         "NVIDIA GeForce RTX 3050",
         "NVIDIA GeForce RTX 4050"]
    )

display_size = st.slider(
        "Display Size",
        11.0,18.0,15.6
    )

resolution_width = st.selectbox(
        "Resolution Width",
        [1366,1920,2560,3840]
    )

resolution_height = st.selectbox(
        "Resolution Height",
        [768,1080,1440,2160]
    )

os_name = st.selectbox(
        "Operating System",
        ["Windows 11 OS","Windows 10 OS",
         "Mac OS","Ubuntu OS"]
    )

warranty = st.number_input(
        "Warranty",
        0,5,1
    )

predict = st.button("💰 Predict Price")
    

if predict:

    data = pd.DataFrame([{
        "brand": brand,
        "spec_rating": spec_rating,
        "processor": processor,
        "CPU": cpu,
        "Ram": ram,
        "Ram_type": ram_type,
        "ROM": rom,
        "ROM_type": rom_type,
        "GPU": gpu,
        "display_size": display_size,
        "resolution_width": resolution_width,
        "resolution_height": resolution_height,
        "OS": os_name,
        "warranty": warranty
    }])

    prediction = model.predict(data)[0]

    st.markdown(
        f"""
        <div style="
            background:#16a34a;
            padding:25px;
            border-radius:15px;
            text-align:center;
            color:white;
            font-size:32px;
            font-weight:bold;">
            💰 Predicted Price<br>
            ₹ {prediction:,.0f}
        </div>
        """,
        unsafe_allow_html=True
    )