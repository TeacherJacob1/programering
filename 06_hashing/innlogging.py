import hashlib
import secrets

brukernavn = "admin"
passord = "Mars2027"

salt = secrets.token_bytes(16)
print("Salt: ", salt)

hashverdi = hashlib.sha256(salt + passord.encode()).hexdigest()

print(hashverdi)

#Input for brukernavn og passord
brukernavnInput = input("Brukernavn: ")
passordInput = input("Passord: ")

hashetInput = hashlib.sha256(salt + passordInput.encode()).hexdigest()


#Sjekk om brukernavn og passord er riktig 
if brukernavnInput.upper() == brukernavn.upper() and hashverdi == hashetInput:
    print("Innloging vellyket")
else:
    print("Feil brukernavn eller passord")

