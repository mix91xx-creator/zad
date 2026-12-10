def podzialka(wyrazenie):
    znaki = []

    i = 0
    n = len(wyrazenie)

    dozwolone = set("0123456789.+-*/() ")

    for char in wyrazenie:
        if char not in dozwolone:
            raise ValueError(f"Niedozwolony znak w wyrażeniu: '{char}'")

    while i < n:
        char = wyrazenie[i]

        if char == " ":
            i += 1
            continue

        liczba_ujemna = (
            char == "-"
            and (len(znaki) == 0 or znaki[-1] in ("(", "+", "-", "*", "/"))
        )

        if char.isdigit() or char == "." or liczba_ujemna:
            liczba = ""
            kropki = 0

            if liczba_ujemna:
                liczba += "-"
                i += 1

                while i < n and wyrazenie[i] == " ":
                    i += 1

                if i >= n or (not wyrazenie[i].isdigit() and wyrazenie[i] != "."):
                    raise ValueError("Złe użycie minus")

            while i < n and (wyrazenie[i].isdigit() or wyrazenie[i] == "."):
                if wyrazenie[i] == ".":
                    kropki += 1
                liczba += wyrazenie[i]
                i += 1

            if kropki > 1 or liczba in (".", "-."):
                raise ValueError(f"Nieprawidłowa liczba: '{liczba}'")
            znaki.append(str(float(liczba)) if "." in liczba else liczba)
            continue

        if char in "+-*/()":
            znaki.append(char)
            i += 1
            continue

    if not znaki:
        raise ValueError("pusto")

    return znaki


def ONP(znaki):
    kolejnosc = {"+": 1, "-": 1, "*": 2, "/": 2}
    wynik = []
    znakii = []
    
    poprzedni = None

    for znak in znaki:
        if znak not in kolejnosc and znak not in ("(", ")"):

            if poprzedni in ("liczba", "Pnawias"):
                raise ValueError("Brak działania między liczbami lub po nawiasie")
            wynik.append(znak)
            poprzedni = "liczba"

        elif znak in kolejnosc:
            if poprzedni in (None, "dzialanie", "Lnawias"):
                raise ValueError(f"Nieoczekiwane dzialanie: '{znak}'")

            while (znakii and znakii[-1] in kolejnosc and kolejnosc[znakii[-1]] >= kolejnosc[znak]):
                wynik.append(znakii.pop())
            znakii.append(znak)
            poprzedni = "dzialanie"

        elif znak == "(":
            if poprzedni in ("liczba", "Pnawias"):
                raise ValueError("Brak działania przed nawiasem otwierającym")
            znakii.append(znak)
            poprzedni = "Lnawias"

        elif znak == ")":
            if poprzedni in (None, "dzialanie", "Lnawias"):
                raise ValueError("Nieprawidłowe zamknięcie nawiasu")

            while znakii and znakii[-1] != "(":
                wynik.append(znakii.pop())

            if not znakii:
                raise ValueError("Niezamknięty nawias zamykający")
            znakii.pop()
            poprzedni = "Pnawias"

    if poprzedni == "dzialanie":
        raise ValueError("Wyrażenie nie może kończyć się działaniem")

    while znakii:
        top = znakii.pop()
        if top == "(":
            raise ValueError("Brakujący nawias zamykający")
        wynik.append(top)

    return wynik

def licz_onp(ONP):
    znakii = []
    dzialania = {"+", "-", "*", "/"}

    for znak in ONP:
        if znak not in dzialania:
            znakii.append(float(znak))

        else:

            if len(znakii) < 2:
                raise ValueError("za mało argumentów dla działania")
            b = znakii.pop()
            a = znakii.pop()

            if znak == "+":
                znakii.append(a + b)
            elif znak == "-":
                znakii.append(a - b)
            elif znak == "*":
                znakii.append(a * b)
            elif znak == "/":
                if b == 0:
                    raise ZeroDivisionError("Dzielenie przez zero")
                znakii.append(a / b)

    wynik = znakii[0]

    return int(wynik) if wynik.is_integer() else round(wynik, 10)

def main():
    print("Kalkulator ONP")
    wyrazenie = input("Podaj wyrażenie: ")

    try:
        znaki = podzialka(wyrazenie)
        onp = ONP(znaki)
        wynik = licz_onp(onp)
        print(f"Postać ONP: {' '.join(onp)}")
        print(f"Wynik: {wynik}")
    except (ValueError, ZeroDivisionError) as e:
        print(f"Błąd: {e}")

if __name__ == "__main__":
    main()
