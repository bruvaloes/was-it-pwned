# Was It Pwned?

This repository contains the practical implementation developed for a Computer Security seminar. The project demonstrates the data protection and verification methodology used by the *Have I Been Pwned* website, illustrating how a credential can be checked for leaks without ever exposing it during the process.

The theoretical background and cryptographic techniques applied in this code come from the chapters studied in the course's textbook.

## Methodology (K-Anonymity and SHA-1)

The system avoids exposing the password by combining a one-way hash function (SHA-1) with the anonymity model known as *k-Anonymity*. The verification flow works as follows:

1. **Local processing:** It isn't safe to let the password travel through the program in plain text, so the client-side script immediately applies the SHA-1 function, turning the password into a 160-bit hexadecimal code.
2. **Fragmentation:** The client splits that hash and sends only the prefix (first 5 characters) to the server.
3. **Lookup:** The server searches for that prefix in its breach database and returns a list of all the suffixes (the rest of the hash) associated with that prefix.
4. **Validation:** The client receives the list of suffixes and checks, on its own machine, whether its original suffix is among the returned results.

With this architecture, even if the communication is intercepted, an attacker only gets access to a 5-character fragment, which isn't enough to reverse or deduce the original password.

## Demo structure

The application runs directly in the terminal, with no external dependencies. It only uses Python's native `hashlib`, `time` and `os` modules.

To start the demo, run:
```bash
python pwned.py
```
