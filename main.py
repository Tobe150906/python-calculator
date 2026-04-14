from operations import optellen, aftrekken, delen, vermenigvuldigen

def krijggetallen():
    try:
        a = float(input("Geef getal 1: "))
        b = float(input("geef getal 2: "))

        return a, b
    except ValueError:
        print("ongeldige input, probeer opnieuw")
        return None, None
while True:
    print("\nCalculator")
    print("optellen 1")
    print("aftrekken 2")
    print("vermenigvuldigen 3")
    print("delen 4")
    print("stoppen 5")

    keuze = input("maak een keuze")

    

    a, b= krijggetallen()
    if a is None:
        continue

    try:
        
        if keuze == "1":
            print("resultaat", optellen(a, b))
        elif keuze == "2":
            print ("resultaat", aftrekken(a, b))
        elif keuze == "3":
            print ("resultaat", vermenigvuldigen(a,b))
        elif keuze == "4":
            print("resultaat", delen(a,b))
        elif keuze == "5":
            print("programma stoppen")
            break
        else:
            print("ongeldige keuze")
    except ValueError as e:
        print("Fout:", e)

#aanpassing voor github repo test
