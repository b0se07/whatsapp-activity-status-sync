import json

def send_command(process, message) :
    process.stdin.write(json.dumps(message)+ '\n')
    process.stdin.flush()