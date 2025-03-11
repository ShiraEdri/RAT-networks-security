# Remote Access Trojan (RAT) Project

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Commands](#commands)
- [Disclaimer](#disclaimer)

## Overview
This repository contains a Python-based Remote Access Trojan (RAT) that allows remote command execution and file encryption/decryption. The project consists of two components:

- `attacker.py`: Acts as the attacker's server, allowing remote control over a compromised machine.
- `target.py`: Runs on the victim's machine, establishes a connection to the attacker, and executes received commands.

## Features
- **Remote Command Execution**: Enables remote shell command execution on the target system.
- **Persistent Connection**: Reconnects periodically if the connection is lost.
- **File Encryption/Decryption**: Implements ransomware functionality using Base64 encoding.
- **Ransom Message Display**: Shows a fullscreen ransom message after encryption.

## Installation
### Prerequisites
- Python 3.x
- Required libraries (ensure they are installed before running the scripts):
  ```sh
  pip install tkinter
  ```

### Setup
1. Clone the repository:
   ```sh
   git clone https://github.com/yourusername/rat-project.git
   cd rat-project
   ```
2. Modify `ATTACKER_IP` in `target.py` to match the attacker's IP address.

## Usage
### Starting the Attacker (Server)
1. Run the attacker's script:
   ```sh
   python attacker.py
   ```
2. Wait for a connection from the target machine.
3. Once connected, enter commands to execute on the victim’s system.

### Deploying the Target (Victim) Script
1. Run `target.py` on the victim's machine:
   ```sh
   python target.py
   ```
2. The script will attempt to connect to the attacker's server.
3. Once connected, it will execute received commands and return output.

## Commands
- **General Commands:**
  - Any shell command (e.g., `ls`, `whoami`, `cd <directory>`)
  - Quit session: `q`
- **Ransomware Operations:**
  - Encrypt files: `encrypt <path>`
  - Force encrypt: `encrypt -f <path>`
  - Decrypt files: `decrypt <path>`
  - Force decrypt: `decrypt -f <path>`

## Disclaimer
> **Warning:** This project is intended for educational and ethical research purposes only. Unauthorized use, deployment, or modification of this software to gain unauthorized access to systems is illegal. The author assumes no liability for misuse or damage caused by this code.

## Contributors

- Shira Weiss Edri
- Sahar Cohen
- Gal Elisha
