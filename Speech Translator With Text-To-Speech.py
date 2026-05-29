import speech_recognition as sr
import pyttsx3
from googletrans import Translator # Google Translate API
# Initilaize Text-To-Speech Engine
def Speak(Text, Language="en"):
    Engine = pyttsx3.init()
    Engine.setProperty('rate', 150) # Speed of Speech
    Voices = Engine.getProperty('voices')
    # Set Voice for Englis or other Language if supported by pyttsx3
    if Language == "en":
        Engine.setProperty('voice', Voices[0].id) # Default English Voice
    else:
        Engine.setProperty('voice', Voices[1].id) # Fallback to another Voice if available
    Engine.say(Text)
    Engine.runAndWait()
# Speech-To-Text: Recognize the Spoken Language(English)
def Speech_To_Text():
    Recognizer = sr.Recognizer()
    with sr.Microphone() as Source:
        print("???? Please Speak now in English...")
        Audio = Recognizer.listen(Source)
    try:
        print("????? Recognizing Speech...")
        Text = Recognizer.recognize_google(Audio, language='en-US') #Use English for Speech Recognition
        print(f"✅You Said: {Text}")
        return Text
    except sr.UnknownValueError:
        print("❌Could not Understand the Audio.")
    except sr.RequestError as e:
        print(f"❌ API Error: {e}")
        return ""
# Translate Text Using Google Translate API
def Translate_Text(Text, Target_Language="es"):
    Translator = Translator()
    Translation = Translator.translate(Text, dest=Target_Language)
    print(f"???? Translated Text: {Translation.Text}")
    return Translation.text

# Display Language Options to the User

def Display_Language_Options():
    print("???? Available Translation Languages: ")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")
    print("9. Yoruba (yo)")
    print("10. Hausa (ha)")
    
    # Users Selects Language
    Choice = input("Please Select the Target Language Number (1-10): ")
    Language_Dictionary = {
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "bn",
        "5": "mr",
        "6": "gu",
        "7": "ml",
        "8": "pa",
        "9": "yo",
        "10": "ha"
    }
    return Language_Dictionary.get(Choice, "es") # Default to Spanish if Invalid input

# Main Funtion to Combine all Steps
def Main():
    # STEP 1: Dispaly Language Options and Get the User's Choice
    Target_Language = Display_Language_Options()
    
    # STEP 2: Speech-to-Text (Recognizing English Speech)
    Original_Text = Speech_To_Text()
    
    if Original_Text:
        # STEP 3: Translate the Selected Target Language
        Translated_Text = Translate_Text(Original_Text, Target_Language=Target_Language)
        
        # STEP 4: Text-to-Speech (Transkte Output and Speak it)
        Speak(Translated_Text, Language="en") # Speak the Translation in English
        print("✅Translation Completed and Spoken Out Loud!")
        
if __name__ == "__main__":
    Main()