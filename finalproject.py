# “Ether: AI‑Powered Voice Assistant with Gemini Integration”
import pyttsx4 as tts
import speech_recognition as sr
import datetime as dt
import google.genai as genai

class VoiceAssistant:
    def __init__(self, name = "Ether"):
        self.name = name
        greet = "Hello, Good "
        current_hour = dt.datetime.now().hour
        if current_hour < 12:
            greet += "morning "
        elif current_hour < 18:
            greet += "afternoon"
        elif current_hour < 22:
            greet += "evening "
        else:
            greet += "night"
        greet += ", Sir"
        self.text_to_voice(greet)
        self.client = genai.Client(api_key="AIzaSyCz7dcw-4tZdni8NqMmhSZFoC1yqHpzcmU")
        
    def text_to_voice(self, text):
        print(self.name, "said:", text)
        voice_engine = tts.init()
        voice_engine.say(text)
        voice_engine.runAndWait()
        
    def get_answer(self, question): 
        if question in ('what is your name', "what's your name", 
        "whats your name", 'what is yor name', "what's yor name", 
        "whats yor name"):
            answer = f"My name is {self.name}, Sir"
        elif question in ('who are you', 'hu r u'):
            answer = "I am your voice assistant, Sir"
        elif question in ('how are you', 'how r u'):
            answer = "I am fine thank you, Sir"
        elif 'what' in question or 'when' in question or 'why' in question or 'how' in question or 'who' in question or 'tell' in question:
            answer = self.client.models.generate_content(model='gemini-2.5-flash', 
            contents = question + " and please keep it short")
            is_ai_generated = True
            is_long_answer = False
            return answer, is_ai_generated, is_long_answer
        elif 'create' in question or 'write' in question or 'generate' in question:
            answer = self.client.models.generate_content_stream(
            model = 'gemini-2.5-flash', 
            contents = question + " and keep it in 100 words only")
            is_ai_generated = True
            is_long_answer = True
            return answer, is_ai_generated, is_long_answer
        is_ai_generated = False
        is_long_answer = False
        return answer, is_ai_generated, is_long_answer
        
    def voice_to_text(self):
        r = sr.Recognizer()
        with sr.Microphone() as m:
            print(self.name, "saying: Say something, I am listening, Sir")
            voice = r.listen(m)
        try:
            text = r.recognize_google(voice)
        except Exception:
            return None
        else:
            return text

va = VoiceAssistant()
while True:
    question = va.voice_to_text()
    if question is not None:
        if 'stop' in question or 'exit' in question or 'quit' in question:
            print("You said:", question)
            break    
        print("You asked:", question)
        answer, is_ai_generated, is_long_answer = va.get_answer(question)
        if is_ai_generated and is_long_answer:
            va.text_to_voice("Please wait, I am getting your answer, Sir")
            for line in answer:
                line = line.text
                if '*' in line:
                    line = line.replace("*", "")
                if '#' in line:
                    line = line.replace("#", "")
                print(line)
            va.text_to_voice("End of your answer, Sir")
        elif is_ai_generated and not is_long_answer:
            answer = answer.text
            va.text_to_voice(answer)
        else:
            va.text_to_voice(answer)
    else:
        va.text_to_voice("I did not understand what you said, Sir")
    
va.text_to_voice("Thank you, I am leaving now, Sir")