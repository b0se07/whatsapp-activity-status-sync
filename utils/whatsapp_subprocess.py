import subprocess

def start_whatsapp():
    # Start WhatsApp Node As Subprocess
    process = subprocess.Popen(
            ["node", "whatsapp/helper.js"],
            # # To Open Node In Diffrent Tab. --Doesnt give ouputs into python console
            # ["cmd.exe", "/c", "start", "cmd.exe", "/k", "node whatsapp/helper.js"],
            stdin = subprocess.PIPE,
            stdout = subprocess.PIPE,
            text = True
        )
    return process

def wait_for_whatsapp(process):
    # Load WhatsApp Booting Logs
    while True:
        line = process.stdout.readline().strip()

        if line :
            print("Node: ", line)

        if line == "READY" :
            print("\n-- WhatsApp Page Is Loaded !\n")
            break

        if line == "READY_TIMEOUT" :
            print("\n-- [READY_TIMEOUT] WhatsApp Page Should Be Loaded !\n")
            break

def stop_whatsapp(process):
    # Stop Node Server, Stop Subprocess
    if process.poll() is None :
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(process.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
