import requests
import streamlit as st
# import json

# define URL of the API to returns a randon picture
# as picture for today may not be available or public

api_key = "ZEbWKS3nsWZeWzE1WJyb9jbi2YYsmebPvaXU2tod"
url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}&count=1"

# Get API
response = requests.get(url)

# Covert bytes into json which returns a list with one dictionary
data = response.json()
# print(type(data))
# print(data)
# content = response.content
# data = json.loads(content.decode("utf-8"))

# Fetch title from first and only dictionary item of the list
image_title = data[0]["title"]
# render title on web
st.title(image_title)

# Fetch image url from the list
image_url = data[0]["url"]
# get byte data for image
image_response = requests.get(image_url)
# render image on web
st.image(image_response.content)

# Fetch image explanation from the list
image_description = data[0]["explanation"]
# render description on web
st.write(image_description)
