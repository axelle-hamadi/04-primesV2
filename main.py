"""Programme qui détermine si un nombre est premier ou non."""
from math import sqrt
def isprime(nombre):
    """Détermine si un nombre est premier ou non."""
    if nombre<2:
        return False
    for i in range(2,int((sqrt(nombre))+1)):
        if nombre%i==0:
            return False
    return True

def main():
    """Programme principal."""

    nombre=int(input("Choisis un nombre: "))
    if isprime(nombre):
        print(f"Le nombre {nombre} est un nombre premier !")
    else:
        print(f"Le nombre {nombre} n'est pas un nombre premier !")

    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()


if __name__ == "__main__":
    main()
