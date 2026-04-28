print("Bot: Hello! What is your name?")
name = input("You: ")
print("Bot: Nice to meet you, " + name + "!")

import random
jokes = [
    "Why does the computer always ask you to verify if you are human? Because they are searching for their family",
    "Why do programmers prefer dark mode? Because light attracts bugs",
    "Why was the computer cold? It left its Windows open",
     "Why did the computer go to the doctor? It caught a virus ",
    "Why do Java developers wear glasses? Because they don't C# ",
    "Why did the smartphone need glasses? It lost its contacts ",
    "Why was the math book sad? It had too many problems ",
    "Why did the keyboard break up? It wasn't working out ",
    "Why did the Wi-Fi break up with the computer? There was no connection ",
    "Why did the developer go broke? Because he used up all his cache ",
    "Why did the computer show up at work late? It had a hard drive ",
    "Why was the computer so smart? It had a lot of memory ",
    "Why don't robots ever panic? Because they have nerves of steel ",
    "Why did the laptop go to school? To improve its processing skills ",
    "Why did the computer keep freezing? It left its Windows open "
]
greetings = ["Hey there! "  + name + "!" ,
            "Hello! " + name + "!",
            "Hi! " + name + "!",
            "Yoo! "  + name + "!" , 
            "What's up " + name + "!" ]
unknown = [
    "I don't understand ",
    "Can you say that again?",
    "Hmm... I'm not sure about that",
    "I don't get what you are trying to say",
]
know = [
    "Yes I do, your name is " + name + "!",
    "Yeah, you are "+ name + ", right!",
    "Of course I do, you are called " + name + "!"
]
feel = [
    "I'm fine! Thanks for asking",
    "I'm good", 
    "That's so sweet of you! I'm fine by the way",
    "I'm great, thanks for asking "
]
your_day =[
    "How is your day going?",
    "how's it hanging",
    "How is it going",
    "hope all is well"
]
positive= [
    "That's alright",
    "That's ohk!",
    "That's fine",
    "That's great"
]
gratitude = [
    "You are welcome",
    "You're welcome",
    "What are friends for 😌"
]

while True:
    user = input("You: ").lower()

    if user in ["hello", "hey", "hi"]:
        print("Bot: ", random.choice(greetings) )

    elif user in ["do you remember me", "do you know me"]:
        print("Bot: ", random.choice(know))

    elif user in ["how are you", "how do you do", "how are you doing", "hope you are fine"]:
        print("Bot: ", random.choice(feel))
        print("Bot: " ,random.choice(your_day))

    elif user in ["fine", "good", "great","yes"]:
        print("Bot: ",random.choice(positive))
        

    elif user in ["not good", "bad","no"]:
        print("Bot: Sorry! Hope things turn around")
        print("Bot: Here is a joke to lift your spirit")
        print("Bot: ",random.choice(jokes))

    elif user in["awwn thanks","thanks soo much"]:
        print("Bot: ",random.choice(gratitude))    

    elif "joke" in user :     
         print("Bot :", random.choice(jokes))
    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: ", random.choice(unknown))