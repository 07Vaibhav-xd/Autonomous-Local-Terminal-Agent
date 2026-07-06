
import subprocess
import os
from google import genai

client = genai.Client()
def execute_command(command):
    result=subprocess.run(command,shell=True, capture_output=True, text=True)
    if result.returncode==0:
        return [result.stdout,True]
    
    else:
        return [result.stderr,False]

def ask_ai_for_fix(user_command,error_text):
    prompt=f"""You are a strict Windows Terminal expert agent. Your job is ONLY to fix typos or terminal errors.
    The user have given this command: "{user_command}"
    The user got this error in Windows Terminal: "{error_text}"
    
    CRITICAL INSTRUCTIONS:
    1. Do NOT explain what a typo is. Do NOT give general advice about winget, choco, or npm unless relevant.
    2. Be extremely concise. Give your response in exactly 2 lines:
       Line 1: Tell what went wrong in 5 words max.
       Line 2: Provide the exact working command to copy-paste.
       
    Strictly follow this 2-line format! No extra text or greetings.
    """
    response = client.models.generate_content(model='gemini-2.5-flash',contents=prompt)
    lines = response.text.strip().split('\n')
    corrected_cmd = lines[-1].replace('`', '').strip()
    print(f"\n AI Analysis:\n{response.text.strip()}\n")
    return corrected_cmd

    
print("=== AUTONOMOUS TERMINAL AGENT STARTED ===")
print("Type 'exit' to close the agent.\n")

while True:
   
    user_command = input("Agent-Terminal> ")
    
    if user_command.strip().lower() == 'exit':
        print("Goodbye")
        break

    if user_command.strip().lower() == '':
        print("Please! Input some Command")
        continue
        
    if user_command.strip():
        error_msg = execute_command(user_command)
        
        if error_msg[1]==True:
            print(f" Command executed successfully! {error_msg[0] }\n")
        else:
            print(f" OS Error Captured:\n{error_msg[0] }\n")
            print("Asking the Solution from AI \n Sending Prompt..")
            ask_ai_for_fix(user_command,error_msg[0]) 
            choice=input("Enter Y to execute Ai command or N to ignore  ")

            if choice in ["y", "Y"]:
                final_output=execute_command(ask_ai_for_fix((user_command),error_msg[0]))
                print(f"Final output is: {final_output}")
            else:
                print("Execution stoped by user")


