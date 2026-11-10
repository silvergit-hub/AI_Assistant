import ai_engine

# Ai Chat and responses
while True:
    print("")
    prompt = input("Prompt: ").strip()
    if prompt =="":
        break
    else:
        ai_engine.response(prompt)