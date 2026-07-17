import streamlit as st
import random
import string

st.set_page_config(page_title="Password Generator", page_icon="🔒")

st.title("🔒 Random Password Generator")
st.write("Generate a secure random password.")

length = st.slider("Select password length", 4, 32, 12)

use_upper = st.checkbox("Include Uppercase Letters", value=True)
use_digits = st.checkbox("Include Numbers", value=True)
use_symbols = st.checkbox("Include Symbols", value=True)

characters = string.ascii_lowercase

if use_upper:
    characters += string.ascii_uppercase

if use_digits:
    characters += string.digits

if use_symbols:
    characters += string.punctuation

if st.button("Generate Password"):
    password = "".join(random.choice(characters) for _ in range(length))
    st.success(password)
