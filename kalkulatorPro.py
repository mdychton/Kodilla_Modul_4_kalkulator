import logging

# --- konfiguracja loggera ---
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("kalkulatorPro.log", encoding="utf-8")]),  # zapis do pliku, usuniecie polskich znakow])   
    


# --- funkcje pomocnicze ---

def get_operation():
    logging.debug("Pobieranie operacji od użytkownika")
    return input(
        "Podaj działanie: "
        "1 Dodawanie, 2 Odejmowanie, 3 Mnożenie, 4 Dzielenie: "
    )


def get_number(prompt):
    value = input(prompt)
    logging.debug(f"Wczytano wartość (string): {value}")
    number = float(value)
    logging.debug(f"Przekonwertowano na float: {number}")
    return number


def calculate(operation, a, b):
    logging.debug(f"Start obliczeń: operation={operation}, a={a}, b={b}")

    if operation == "1":
        logging.info(f"Dodaję {a:.2f} i {b:.2f}")
        return a + b

    elif operation == "2":
        logging.info(f"Odejmuję {a:.2f} i {b:.2f}")
        return a - b

    elif operation == "3":
        logging.info(f"Mnożę {a:.2f} i {b:.2f}")
        return a * b

    elif operation == "4":
        logging.info(f"Dzielę {a:.2f} i {b:.2f}")
        return a / b

    else:
        logging.error("Niepoprawna operacja - możliwe wartości: 1, 2, 3, 4")
        return None


def display_result(result):
    if result is not None:
        logging.debug(f"Wyświetlanie wyniku: {result}")
        print(f"Wynik to {result:.2f}")
    else:
        print("Nie udało się wykonać obliczenia")
        logging.error("Nie można wyświetlić wyniku - brak wartości")


# --- główna funkcja programu ---

def main():
    logging.debug("Start programu")

    operation = get_operation()
    a = get_number("Podaj składnik 1: ")
    b = get_number("Podaj składnik 2: ")

    result = calculate(operation, a, b)
    display_result(result)

    logging.debug("Koniec programu")


# --- uruchomienie programu ---
if __name__ == "__main__":
    main()
