from supabase import create_client, client

# 1. credenciales de conexión (sustituir con las de tu proyecto)
URL = "https://pgsuqhvzesrzzchprltm.supabase.co"
KEY = "sb_publishable_nggcjzT8Mr3rzfbykj26iA_QJ6jcOeY"

supabase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE CLIENTES ===")
correo = input("Ingresa tu correo electrónico: ")
contrasena = input("crea una contraseña (minimo 6 caracteres): ")

# 2. Registro y envio auntomático de correo de verificación
try:
    respuesta = supabase.auth.sing_up({
        "email": correo,
        "password": contrasena
    })
    print("\n¡Registro exitoso!")
    print("Se ha enviado un correode verificación a:", correo)
    print("Revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("\nOcurrio un error al registrar:", error)
