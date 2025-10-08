import faker
import random

fake = faker.Faker('es_ES')

usuarios = {}

print("Xerando datos")
for i in range(1, 16): 
    codigo_usuario = i
    nome_completo = fake.name()
    direccion = fake.address()
    email = fake.email()
    telefono = fake.phone_number()
    
    usuarios[codigo_usuario] = {
        "nome": nome_completo,
        "direccion": direccion,
        "email": email,
        "telefono": telefono
    }

print("DATOS DE USUARIOS")

for codigo, datos in usuarios.items():
    print(f"Código: {codigo}")
    print(f"  Nome: {datos['nome']}")
    print(f"  Dirección: {datos['direccion']}")
    print(f"  Email: {datos['email']}")
    print(f"  Teléfono: {datos['telefono']}")
    print("..............................................")

codigos_usuarios = list(usuarios.keys())
cod_afortunado = random.choice(codigos_usuarios)
afortunado = usuarios[cod_afortunado]["nome"]

print("------------------------")
print(f"O usuario chamado {afortunado} foi o afortunado")