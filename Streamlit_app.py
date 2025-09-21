from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Flask is Connected"
if __name__=="__main":
    app.run(debug=True)
import streamlit as st
st.title('Car Price Prediction')