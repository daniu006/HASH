import socket
import hashlib
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

HOST = "0.0.0.0"
PORT = 5005

# Leer clave privada
with open("private_key.pem", "rb") as f:
    private_key = RSA.import_key(f.read())

cipher = PKCS1_OAEP.new(private_key)

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print("Servidor iniciado...")
print("Esperando mensajes...")

while True:

    datos, direccion = server.recvfrom(4096)

    # Separar mensaje cifrado y hash
    mensaje_cifrado, hash_cliente = datos.split(b"|||")

    # Descifrar mensaje
    mensaje = cipher.decrypt(mensaje_cifrado)

    # Calcular hash en el servidor
    hash_servidor = hashlib.sha256(mensaje).hexdigest()

    print("\n==============================")
    print("Cliente:", direccion)
    print("Mensaje:", mensaje.decode())

    print("\nHash recibido del cliente:")
    print(hash_cliente.decode())

    print("\nHash calculado por el servidor:")
    print(hash_servidor)

    # Comparar hashes
    if hash_cliente.decode() == hash_servidor:
        print("\nIntegridad verificada")
        respuesta = "Mensaje recibido correctamente"
    else:
        print("\nIntegridad comprometida")
        respuesta = "Error: el mensaje fue modificado"

    server.sendto(respuesta.encode(), direccion)