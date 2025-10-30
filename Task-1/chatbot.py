# -------------------------------------------------------------
# Rule-Based Chatbot (AI Virtual Internship - Task 1)
# Description: A simple chatbot that responds to user queries
#              using predefined rules and keyword matching.
# -------------------------------------------------------------

import datetime

def chatbot():
    print("🤖 Chatbot: Hey there! I'm your virtual assistant. Type 'bye' anytime to exit.\n")
    
    while True:
        user_input = input("👤 You: ").lower().strip()
        
      
        if any(word in user_input for word in ["hello", "hi", "hey", "hola"]):
            print("🤖 Chatbot: Hello! How's your day going?")
        
       
        elif "how are you" in user_input:
            print("🤖 Chatbot: I'm doing great — running at full CPU speed! What about you?")
        
        
        elif "your name" in user_input:
            print("🤖 Chatbot: I'm RuleBot, your friendly AI assistant.")
        
       
        elif "time" in user_input:
            now = datetime.datetime.now()
            print(f"🕒 Chatbot: The current time is {now.strftime('%I:%M %p')}.")
        
        elif "date" in user_input or "day" in user_input:
            today = datetime.date.today()
            print(f"📅 Chatbot: Today's date is {today.strftime('%A, %d %B %Y')}.")
        
        
        elif "weather" in user_input:
            print("🌤️ Chatbot: I can't fetch real weather yet, but I'd say it's a bright day for learning AI!")
        
  
        elif "good" in user_input or "great" in user_input:
            print("🤖 Chatbot: That's awesome! Keep up the positive vibes!")
        
        elif "sad" in user_input or "bad" in user_input:
            print("🤖 Chatbot: Oh no! Don't worry, things will get better soon 😊")
        
        
        elif "bye" in user_input or "exit" in user_input or "quit" in user_input:
            print("🤖 Chatbot: Goodbye! Keep exploring AI and have an amazing day! 👋")
            break
        
     
        else:
            print("🤖 Chatbot: Hmm… I'm not sure I understand. Could you rephrase that?")
            


if __name__ == "__main__":
    chatbot()
