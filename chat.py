chat = [
    {"role": "user", "text": "  Hello THERE  "},
    {"role": "assistant", "text": "Hi, how can I help?"},
    {"role": "user", "text": "what is    RAG"},
]
new_text = "  Thanks   A lot "



def clean(text):
    t = text.lower().split()
    return " ".join(t)

def add_message(chat, role, text):
    chat.append({"role": role, "text": text})
    return chat
  
add_message(chat, "user", new_text)

for c in chat:
    print(clean(c["role"] + ": " + c["text"]))
    
    
mes = 0
words = 0

for k in chat:
    if k["role"] == "user":
        mes = mes + 1
        words = words + len(k["text"].split())
        
print(f"user messages: {mes}")
print(f"user words: {words}")
