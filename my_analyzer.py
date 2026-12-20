error_messages = {}
with open('my_logs.txt', 'r',encoding = 'utf-8') as file:
    for line in file:
         if "ERROR" in line:
           parts = line.strip().split(" ", 2)
           message = parts[2] if len(parts) > 2 else "Unknown Error"
           error_messages[message] = error_messages.get(message, 0) + 1
print(error_messages)

        

