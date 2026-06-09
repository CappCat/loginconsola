import sys
import requests
import getpass

API_BASE = "http://localhost:8080/auth"


def register():
	print("--- Registro ---")
	username = input("Usuario: ").strip()
	email = input("Correo electrónico: ").strip()
	password = getpass.getpass("Contraseña: ")

	payload = {"username": username, "email": email, "password": password}
	try:
		r = requests.post(f"{API_BASE}/register", json=payload, timeout=100)
	except requests.RequestException as e:
		print("Error al conectar con la API:", e)
		return

	if r.status_code == 201:
		data = r.json()
		print("Registrado correctamente:")
		print("  id:", data.get("id"))
		print("  usuario:", data.get("username"))
	elif r.status_code == 409:
		print("Registro fallido: el usuario ya existe")
	else:
		try:
			print("Error:", r.json())
		except Exception:
			print("Respuesta inesperada:", r.status_code, r.text)


def login():
	print("--- Iniciar sesión ---")
	username = input("Usuario: ").strip()
	password = getpass.getpass("Contraseña: ")

	payload = {"username": username, "password": password}
	try:
		r = requests.post(f"{API_BASE}/login", json=payload, timeout=100)
	except requests.RequestException as e:
		print("Error al conectar con la API:", e)
		return

	if r.status_code == 200:
		data = r.json()
		print("Inicio de sesión exitoso:")
		print("  id:", data.get("id"))
		print("  usuario:", data.get("username"))
	elif r.status_code == 401:
		print("Credenciales inválidas")
	else:
		try:
			print("Error:", r.json())
		except Exception:
			print("Respuesta inesperada:", r.status_code, r.text)


def checkout_example_transactional():
	print("--- Ejecutando transacción (endpoint /tx/checkout) ---")
	payload = {
		"username": "alice",
		"items": [
			{"sku": "SKU-ABC", "quantity": 2},
			{"sku": "SKU-XYZ", "quantity": 1}
		]
	}
	try:
		r = requests.post("http://localhost:8080/tx/checkout", json=payload, timeout=100)
	except requests.RequestException as e:
		print("Error al conectar con la API de transacciones:", e)
		return

	print("Código de estado:", r.status_code)
	try:
		print(r.json())
	except Exception:
		print(r.text)


def checkout_example_nontransactional():
	print("--- Ejecutando checkout no transaccional (endpoint /checkout) ---")
	payload = {
		"username": "alice",
		"items": [
			{"sku": "SKU-ABC", "quantity": 2},
			{"sku": "SKU-XYZ", "quantity": 1}
		]
	}
	try:
		r = requests.post("http://localhost:8080/checkout", json=payload, timeout=100)
	except requests.RequestException as e:
		print("Error al conectar con la API de checkout:", e)
		return

	print("Código de estado:", r.status_code)
	try:
		print(r.json())
	except Exception:
		print(r.text)


def main():
	print("Cliente de consola para la API de autenticación en http://localhost:8080/auth")
	while True:
		print("\nElige una opción:")
		print("  1) Registrarse")
		print("  2) Iniciar sesión")
		print("  3) Ejecutar checkout (no transaccional)")
		print("  4) Ejecutar checkout (con transacciones)")
		print("  5) Salir")
		choice = input("> ").strip()
		if choice == "1":
			register()
		elif choice == "2":
			login()
		elif choice == "3":
			checkout_example_nontransactional()
		elif choice == "4":
			checkout_example_transactional()
		elif choice == "5":
			print("Adiós")
			sys.exit(0)
		else:
			print("Opción inválida")


if __name__ == "__main__":
	main()

