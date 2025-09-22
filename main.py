
#### Fonction secondaire


def isprime(p):

    p = int(input("Entrez un nombre"))
    premier = True
    for d in range(2,p):
        if p%d == 0:
            premier = False
            break
    print(premier)


#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici

    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
