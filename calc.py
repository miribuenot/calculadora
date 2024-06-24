def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def main():
    resultado_suma1 = sumar(1, 2)
    resultado_suma2 = sumar(3, 4)
    
    print(f"Resultado de sumar 1 y 2: {resultado_suma1}")
    print(f"Resultado de sumar 3 y 4: {resultado_suma2}")
    
    resultado_resta1 = restar(6, 5)
    resultado_resta2 = restar(8, 7)
    
    print(f"Resultado de restar 5 de 6: {resultado_resta1}")
    print(f"Resultado de restar 7 de 8: {resultado_resta2}")

if __name__ == "__main__":
    main()
