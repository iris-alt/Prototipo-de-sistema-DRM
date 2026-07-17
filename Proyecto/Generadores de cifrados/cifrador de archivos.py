"""Cifrador de ficheros"""


#Importamos los paquetes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
import os

base_de_datos="Base_de_datos"
# Nombre del archivo de entrada y salida

fichero_salida = r"Base_de_datos\video.mp4.enc"
ruta_licencias=r"Base_de_datos\video.mp4"
# Encontramos el fichero y cogemos su contenido para ver de cuantos bytes hacemos la llave
with open(ruta_licencias, 'rb') as cman:
    contenido = cman.read()

# Clave AES de 16 bytes (puedes usar una aleatoria o fija)
key = os.urandom(16) #Creamos una clave para inicializar el algoritmo AES
print("\n",key)

iv = os.urandom(16) #Creamos una clave para inicializar el algoritmo AES
print("\n",iv)


#Ya lo hemos generado y han salido estas

aesCipher_licencias = Cipher(algorithms.AES(key), modes.CBC(iv))
aesDecryptor_licencias = aesCipher_licencias.decryptor()


def encriptador_simétrico(data,aes_cipher):
    aesEcryptor = aes_cipher.encryptor()
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(data)+padder.finalize()
    contenido_cifrado = aesEcryptor.update(padded_data) +aesEcryptor.finalize()
    return contenido_cifrado

def desencriptador_simétrico(data,aes_cipher):
    aesDecryptor = aes_cipher.decryptor()
    unpadder = padding.PKCS7(128).unpadder()
    texto_descifrado = aesDecryptor.update(data) + aesDecryptor.finalize()
    data_des = unpadder.update(texto_descifrado)+unpadder.finalize()
    return data_des

contenido_cifrado=encriptador_simétrico(contenido,aesCipher_licencias)

with open(fichero_salida, 'wb') as archivo:
    archivo.write(contenido_cifrado)
print(contenido_cifrado)