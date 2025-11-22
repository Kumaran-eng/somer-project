from groq import Groq
client=groq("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")
model="llama3-70b-8192"
def chat():
    print("here groq !! type 'exit'")
    while True:
        user_input=input("you:")
        if user_input.lower()=="exit":
            print("chatbot:goodbye!")
            break
            response=model.generate_content(user_input)
            print("chatbot:",response_text,"\n")
            if__name__=="__main__"
            chat()
