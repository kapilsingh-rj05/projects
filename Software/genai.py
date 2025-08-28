import google.generativeai as genai

genai.configure(api_key = "AIzaSyDiVsFSgM-BMRfSW_96mm3_i48OwETyGSI")

def gemini_api(text):
    model = genai.GenerativeModel(model_name="gemini-2.0-flash")
    response = model.generate_content(text)

    print(response.text)

text = "Tell me about Bharatpur, Rajasthan"
gemini_api(text)