
import random

print("MultiTool")

print("1. Calculator")
print("2. Guess The Number")
print("3. Gambling")

def CalcRun():
    Rechenart = int(input("Nenne deine Rechenart(1/2/3/4): "))
    Zahl1 = int(input("Gib deine erste Zahl an: "))
    Zahl2 = int(input("Gib deine zweit Zahl an: "))

    def add():
        Ergebnis = Zahl1 + Zahl2
        print(Ergebnis)

    def sub():
        Ergebnis2 = Zahl1 - Zahl2
        print(Ergebnis2)

    def multi():
        Ergebnis3 = Zahl1 * Zahl2
        print(Ergebnis3)

    def divi():
        Ergebnis4 = Zahl1 / Zahl2
        print(Ergebnis4)

    if Rechenart == 1:
        add()
    elif Rechenart == 2:
        sub()
    elif Rechenart == 3:
        multi()
    elif Rechenart == 4:
        divi()
    else:
        print("Invalid Number")



def RandomRun():
    print("1. Easy 1-10")
    print("2. Medium 1-20")
    print("3. Hard 1-50")
    print("4. Impossible 1-100")
    UsrAuswahl = int(input("Nenne deine Schwierigkeit(1/2/3/4): "))
    UsrNum = int(input("Nenne deine Nummer: "))
    EasyNum = random.randint(1, 10)
    MidNum = random.randint(1, 20)
    HardNum = random.randint(1, 50)
    Impossible = random.randint(1, 100)

    def Easy():
        if UsrNum == EasyNum:
            print("Richtig, die Zahl war: ", EasyNum)
        else:
            print("Falsch die Zahl war: ", EasyNum)

    def Med():
            if UsrNum == MidNum:
                print("Richtig, die Zahl war: ", MidNum)
            else:
                print("Falsch die Zahl war: ", MidNum)
    def Hard():
            if UsrNum == HardNum:
                print("Richtig, die Zahl war: ", HardNum)
            else:
                print("Falsch die Zahl war: ", HardNum)

    def Imp():
            if UsrNum == Impossible:
                print("Richtig, die Zahl war: ", Impossible)
            else:
                print("Falsch die Zahl war: ", Impossible)

    if UsrAuswahl == 1:
        Easy()
    elif UsrAuswahl == 2:
        Med()
    elif UsrAuswahl == 3:
        Hard()
    elif UsrAuswahl == 4:
        Imp()
    else:
        print("Falsche Auswahl")
    
    
auswahl = int(input("Bitte auswahl treffen: "))


def GamblingRun():
    gambling1 = random.randint(1, 7)
    gambling2 = random.randint(1, 7)
    gambling3 = random.randint(1, 7)   



    if(gambling1 == gambling2 == gambling3):
        print("JAckPOOOT!!")
        print(gambling1, gambling2, gambling3)
    else:
        print(gambling1, gambling2, gambling3)



if (auswahl == 1 ):
    CalcRun()
elif auswahl == 2:
    RandomRun()
elif auswahl == 3:
    GamblingRun()
else:
    print("Invalid")
