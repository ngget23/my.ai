import gradio as gr
from openai import OpenAI

# Initialize the client pointing to DeepSeek's servers
client = OpenAI(
    api_key="sk-7260ab1096b7438d87d9526da422df2f", 
    base_url="https://api.deepseek.com"
)

def chat_with_deepseek(user_message, chat_history):
    # Prepare the conversation history
    messages = [{"role": "system", "content": "You are a helpful AI assistant built by a clever developer."}]
    
    for msg in chat_history:
        messages.append({"role": "user", "content": msg[0]})
        messages.append({"role": "assistant", "content": msg[1]})
        
    messages.append({"role": "user", "content": user_message})

    # Call the DeepSeek-Chat model (or deepseek-reasoner for R1)
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        max_tokens=1024,
        temperature=0.7
    )
    
    bot_reply = response.choices[0].message.content
    chat_history.append((user_message, bot_reply))
    
    return "", chat_history

# Build a simple Web UI using Gradio
with gr.Blocks() as my_app:
    gr.Markdown("# 🤖 My Custom DeepSeek AI")
    chatbot = gr.Chatbot()
    msg = gr.Textbox(label="Type your message here...")
    clear = gr.ClearButton([msg, chatbot])

    msg.submit(chat_with_deepseek, [msg, chatbot], [msg, chatbot])

# Run the application
if __name__ == "__main__":
    my_app.launch()