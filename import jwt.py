import jwt
import time
from jwt import ExpiredSignatureError, InvalidTokenError

#  Clave secreta correcta e incorrecta
SECRET_KEY = "clave_secreta_segura"
WRONG_SECRET_KEY = "clave_incorrecta"

#  Datos del estudiante
payload = {
    "carnet": "1990-20-19580",
    "nombre": "Marlon Eduardo Yax Serech",
    "curso": "Seguridad y Auditoria de Sistemas",
    "seccion": "B",
    "exp": time.time() + 10  # Expira en 10 segundos
}

#  Crear el JWT
token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
print("\n JWT generado:")
print(token)

# Validación correcta
try:
    decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    print("\n Validación con clave correcta:")
    print(decoded)
except InvalidTokenError as e:
    print("\n Token inválido:", str(e))

#  Validación con clave incorrecta
try:
    decoded_wrong = jwt.decode(token, WRONG_SECRET_KEY, algorithms=["HS256"])
    print("\n Validación con clave incorrecta:")
    print(decoded_wrong)
except InvalidTokenError as e:
    print("\n Token inválido con clave incorrecta:", str(e))

# ⏳ Esperar a que expire
print("\n Esperando 10 segundos para que el token expire...")
time.sleep(10)

#  Validación después de expiración
try:
    decoded_expired = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    print("\n Validación después de expiración:")
    print(decoded_expired)
except ExpiredSignatureError:
    print("\n Token expirado: La firma ya no es válida.")
except InvalidTokenError as e:
    print("\n Token inválido:", str(e))
