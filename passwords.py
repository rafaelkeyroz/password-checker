MIN_LENGTH = 8

print(" === Verificador de senhas === ")
print()
password = input("Digite sua senha: ")

password_size = len(password)

if password_size >= MIN_LENGTH:
    result = "Aceita!"
else:
    result = "Muito curta!"

print(f"Sua senha possui {password_size} caracteres. {result}")

