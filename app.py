import streamlit as st 
import ollama 

# set page configuration

st.set_page_config(page_title = "My local AI", page_icon = "🤖")

st.title("🤖 Local llama ChatBot")
st.caption("Running locally with Llama 3.2 - No Data Leaves This PC! Developed by 'Faiza Nayab'")

# ---------------- Memory -----------------
# LLM do not remember the previous messages unless u save it , 
# for this we will use session_state to keep track of the chat history

if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "How can I help you today?"}]

# ----------------- Displaying History ---------------
# Each time we use streamlit app, the scrpt will run from start to finish
# we need to diaplay previous conversation

for i in st.session_state.messages: # loops through every message saved in list
    if i["role"] == "user":
        st.chat_message(i["role"]).write(i["content"])
    else:
        st.chat_message(i["role"]).write(i["content"])

# -----------------------------------------------
# we will collect user data here, will show it then will get a response from ollama

if prompt := st.chat_input("What is in yourr mind."): # this creates one input box at bottom
    # display user message
    st.session_state.messages.append({"role": "user", "content": prompt}) # adds your new message to the memory
    st.chat_message("user").write(prompt) # shows the message on the screen

    # Placeholder for the AI response
    with st.chat_message("assistant"): # open one chat bubble for AI
        response_placeholder = st.empty() # creates one empty space where text will appear
        full_response = ""

        # Call the Local Model
        stream = ollama.chat(
            model='llama3.2',
            messages=[{'role': 'user', 'content': prompt}],
            stream=True,
        )

        for chunk in stream:
            if chunk['message']['content']:
                content = chunk['message']['content']
                full_response += content
                response_placeholder.markdown(full_response + "▌")
        
        # Final update to remove the cursor
        response_placeholder.markdown(full_response)
    
    #Save the AI's response to history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
    