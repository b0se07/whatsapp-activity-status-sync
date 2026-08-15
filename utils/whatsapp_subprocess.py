import subprocess

def start_whatsapp():
    process = subprocess.Popen(
            ["node", "whatsapp/helper.js"],
            stdin = subprocess.PIPE,
            stdout = subprocess.PIPE,
            text = True
        )
    return process

def stop_whatsapp(process):
    if process.poll() is None :
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(process.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )