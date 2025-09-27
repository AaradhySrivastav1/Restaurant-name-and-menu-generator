import streamlit as st 
from secret_key import gemini_api_key
import os
from langchain.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

os.environ['GOOGLE_API_KEY'] = gemini_api_key

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.6)

st.title("Restaurant Name and Menu Generator")
cusine = st.sidebar.selectbox("Pick a cuisine", ("Indian", "Chinese", "American", "Italian", "Mexican","lucknow"))

def generate_restaurant_name_and_menu(cusine):
    prompt_name = PromptTemplate(
        input_variables=["cuisine"],     
        template="I want to open a restaurant of {cuisine} food. Suggest me a fancy name for this, only give me one name without any explanation"
    )   
    formatted_prompt = prompt_name.format(cuisine=cusine)
    name1 = llm.invoke(formatted_prompt)
    restaurant_name = name1.content.strip()

    prompt_item = PromptTemplate(
        input_variables=["restaurant_name"],
        template="Suggest me fancy menu items for {restaurant_name}. Return the response in comma separated format. and seprate the veg and non veg menu items with a new line"
    )
    food_items_chain = prompt_item.format(restaurant_name=restaurant_name)
    name2 = llm.invoke(food_items_chain)
    menu_items = [item.strip() for item in name2.content.split(",")]

    return {"restaurant_name": restaurant_name, "menu_items": menu_items}

if cusine:
    response = generate_restaurant_name_and_menu(cusine)
    st.header(response['restaurant_name'])
    st.write("**Menu Items**")
    for item in response['menu_items']:
        st.write("-", item)