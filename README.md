# Notes Chatbot

A simple Python chatbot that answers questions from your own notes using the Google Gemini API.

Made by **Ashutosh Sharma**.

## Setup
1. Install Python 3.
2. Click **Code → Download ZIP** and extract it.
3. Install the library:
```
pip install google-genai
```
4. Create your own API key in [Google AI Studio](https://aistudio.google.com/apikey).
5. Create a file named `notes.txt` in the same folder and paste your notes into it.

## Run
```
python notes_chatbot.py
```
Paste your API key when asked (it stays hidden). Type `exit` to quit.

## Note
Your notes are sent to Google's Gemini API, so don't use private information.
