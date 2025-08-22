def chatbot():
    print("Chatbot: Hi! Type 'bye' to exit.")

    while True:
        user_input = input().lower()

        if user_input =="hello":
                print("Chatbot: Hi!")
        elif user_input =="how are you":
                print("Chatbot: I am fine, Thanks!")
        elif user_input =="bye":
                print("Chatbot: Goodbye!")
                break#
        else:

            print("Chatbot: Sorry,I don't understand that.")


            
chatbot()
