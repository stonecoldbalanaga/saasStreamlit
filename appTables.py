import streamlit as st
import pandas as pa
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plp

st.logo("image/stock-vector-minimalistic-circular-logo-sample-vector-2278726727.jpg", size="large")
st.title("Display Dynamic Data frames and charts in Streamlit")

data = {
    "Sample A": np.random.randn(50),
    "Sample B": np.random.randn(50),
    "Sample C": np.random.randn(50)
}

df = pa.DataFrame(data)

st.sidebar.header("Preferences")
choice = st.sidebar.radio("Choose a View",
                 ["Data Frame View", "Html", "LineChart", "BarChart", "AreaChart", "HeatMap", "DynamicImage", "StreamingVideo",
                  "Dynamic Video", "Image Download"])

if choice == 'Data Frame View':
    st.header("Displaying data frames in directly")
    st.write("Dataframe has built in functions")
    st.write(df.head(20))
elif choice == 'Html':
    st.header("Displaying data frames in table")
    st.table(df.head(20))
elif choice == 'LineChart':
    st.header("Render Line chart for data frame")
    st.line_chart(df)
elif choice == 'BarChart':
    st.header("Render Bar chart for data frame")
    st.bar_chart(df)
elif choice == 'AreaChart':
    st.header("Render Area chart for data frame")
    ac = st.area_chart(df)
elif choice == 'HeatMap':
    st.header("Custom Visualization with matplotlib and seaborn")
    fig = plp.figure(figsize=(8, 6))
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
    st.pyplot(fig)
elif choice == 'DynamicImage':
    st.header("Displaying Dynamic Content like images and videos")
    st.image("image/stock-vector-minimalistic-circular-logo-sample-vector-2278726727.jpg",
         caption="Dynamic Image",
         width=400)
elif choice == 'StreamingVideo':
    st.header("Displaying streaming video from web")
    st.video("https://www.youtube.com/watch?v=BB-alkZpyyw&list=RDGMEMCMFH2exzjBeE_zAHHJOdxgVMBB-alkZpyyw&start_radio=1")
elif choice == "Dynamic Video":
    if "counter" not in st.session_state:
        st.session_state.counter = 0
    hits = st.button("Dynamic button to view streaming video")
    if hits:
        st.video(
            "https://www.youtube.com/watch?v=BB-alkZpyyw&list=RDGMEMCMFH2exzjBeE_zAHHJOdxgVMBB-alkZpyyw&start_radio=1")
        st.session_state.counter += 1
    st.header(f"Dynamic Button is pressed {st.session_state.counter} times in this session")
elif choice == 'Image Download':
    with open("image/stock-vector-minimalistic-circular-logo-sample-vector-2278726727.jpg", "rb") as file:
        st.download_button(
            label="Download Image",
            data=file,
            file_name="image.jpg",
            mime="image/png"
        )