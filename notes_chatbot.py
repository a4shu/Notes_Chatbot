
# getpass module ko import kar rahe hain.
# Iska use password ya API key input lene ke liye hota hai.
# Jab user API key type karega, toh screen par key visible nahi hogi.
from getpass import getpass


# google.genai library se genai import kar rahe hain.
# Is library ki help se hum Google Gemini AI ko access karenge.
from google import genai


# MODEL naam ka variable banaya hai.
# Isme hum Gemini ke model ka naam store kar rahe hain.
# Aage client ko batayenge ki kaunsa AI model use karna hai.
MODEL = "gemini-3.8-flash"


# open() function ki help se notes.txt file open kar rahe hain.
# "notes.txt" = jis file ko open karna hai uska naam.
# encoding="utf-8" = file ke text ko sahi tarah read karne ke liye.
# "r" mode default hota hai, isliye yahan explicitly nahi likha.
#
# as f = open hui file ko temporarily f naam de rahe hain.
with open("notes.txt", encoding="utf-8") as f:

    # f.read() = file ke andar ka poora text read karega.
    # notes variable mein poore notes ka text store ho jayega.
    notes = f.read()


# genai.Client() ki help se Gemini API client create kar rahe hain.
# API key se Google ko pata chalega ki request kis account se aa rahi hai.
#
# getpass() user se API key lega.
# User ki API key screen par visible nahi hogi.
client = genai.Client(api_key=getpass("API key paste karo (dikhegi nahi): "))


# Gemini ke saath ek nayi chat conversation create kar rahe hain.
chat = client.chats.create(

    # Kaunsa Gemini model use karna hai.
    model=MODEL,

    # config mein hum AI ke behaviour ki settings de rahe hain.
    config={"system_instruction":

            # AI ko instructions de rahe hain.
            # Answer sirf diye gaye notes se dena hai.
            "Answer only from these notes. If the answer is not there, "

            # Agar answer notes mein nahi hai toh AI ko batana hai.
            "say so. Reply in Hinglish.\n\nNOTES:\n" + notes},
            # \n = new line.
            # \n\n = ek blank line chhodna.
            # + notes = notes variable ka text instructions ke saath jodna.
)


# User ko screen par message dikhayenge.
# Isse pata chalega ki ab sawaal pooch sakte hain.
print("Sawaal poocho (band karne ke liye 'exit' likho)")


# while True ka matlab hai loop ko continuously chalate rehna.
# Jab tak break execute nahi hota, loop chalta rahega.
while True:

    # input() user se sawaal lega.
    # "\n" = input se pehle ek new line.
    # .strip() = input ke aage aur peeche ke extra spaces hata dega.
    # User ka sawaal question variable mein store hoga.
    question = input("\nTum: ").strip()


    # .lower() text ko lowercase mein convert karta hai.
    # Agar user EXIT, Exit ya exit likhe, teeno accept honge.
    # == ka matlab hai dono values ko compare karna.
    if question.lower() == "exit":

        # break loop ko turant band kar deta hai.
        break


    # Check kar rahe hain ki user ne blank input toh nahi diya.
    # Agar question empty hai toh condition True hogi.
    if not question:

        # continue current iteration ko skip karke
        # loop ko dobara start kar deta hai.
        continue


    # try block mein woh code likhte hain
    # jisme error aane ki possibility ho.
    try:

        # chat.send_message(question)
        # User ka sawaal Gemini ko bhejta hai.
        #
        # .text = Gemini ke response ka text nikalta hai.
        #
        # print() = response screen par display karta hai.
        print("Bot:", chat.send_message(question).text)


    # Agar try block mein koi error aata hai,
    # toh except block execute hota hai.
    except Exception as error:

        # Error ka message screen par print hoga.
        # error variable mein error ki information hoti hai.
        print("Error:", error)
