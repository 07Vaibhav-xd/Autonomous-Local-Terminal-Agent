import subprocess
def execute_command(command):
    result=subprocess.run(command,shell=True, capture_output=True, text=True)
    return result
print("=== AUTONOMOUS TERMINAL AGENT STARTED ===")
print("Type 'exit' to close the agent.\n")

while True:
   
    user_input = input("Agent-Terminal> ")
    
    if user_input.strip().lower() == 'exit':
        print("Goodbye")
        break

    # if user_input.strip().lower() == '':
    #     print("Please enter any command")
    #     continue
        
    if user_input.strip():
        error_msg = execute_command(user_input)
        
        if error_msg:
            print(f" OS Error Captured:\n{error_msg}\n")
        else:
            print(" Command executed successfully! (No errors caught)\n")