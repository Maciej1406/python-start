imie = input("Jak masz na imię")
temperatura = input("Podaj temperaturę:")

temperatura = int(temperatura)

if temperatura < 10:
    print("zimno,ubierz się")
elif temperatura <25:
    print("jest ok")
else:
    print("gorąco,luz")
    
