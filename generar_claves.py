from Crypto.PublicKey import RSA

# Generar claves RSA de 2048 bits
key = RSA.generate(2048)

# Guardar clave privada
with open("private_key.pem", "wb") as private_file:
    private_file.write(key.export_key())

# Guardar clave pública
with open("public.pem", "wb") as public_file:
    public_file.write(key.publickey().export_key())

print("Claves RSA generadas correctamente.")