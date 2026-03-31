import logging

# Konfiguracja loggera
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("kalkulator.log", encoding="utf-8"),  # zapis do pliku, usuniecie polskich znakow
        logging.StreamHandler()])                                  # wyświetlanie na konsoli, 



logging.debug("Start programu kalkulator")

# Wybór działania
operation = input(
    "Podaj działanie, posługując się odpowiednią liczbą: "
    "1 Dodawanie, 2 Odejmowanie, 3 Mnożenie, 4 Dzielenie: "
)
logging.debug(f"Wybrana operacja: {operation}")

# Pobranie liczb
a_input = input("Podaj składnik 1: ")
b_input = input("Podaj składnik 2: ")
logging.debug(f"Wczytane wartości (string): a={a_input}, b={b_input}")

a = float(a_input)
b = float(b_input)
logging.debug(f"Przekonwertowane na float: a={a}, b={b}")

# Obliczenia
if operation == "1":
    logging.info(f"Dodaję {a:.2f} i {b:.2f}")                       #kazdy logging.info wyswietla info w terminalu (nawet jak nie ma logging.StreamHandler()])  w handlers))
    logging.debug("Wykonuję operację dodawania")
    result = a + b

elif operation == "2":
    logging.info(f"Odejmuję {a:.2f} i {b:.2f}")
    logging.debug("Wykonuję operację odejmowania")
    result = a - b

elif operation == "3":
    logging.info(f"Mnożę {a:.2f} i {b:.2f}")
    logging.debug("Wykonuję operację mnożenia")
    result = a * b

elif operation == "4":
    logging.info(f"Dzielę {a:.2f} i {b:.2f}")
    logging.debug("Wykonuję operację dzielenia")
    result = a / b

else:
    logging.error("Niepoprawny wybór operacji - możliwe wartości: 1, 2, 3, 4")
    print("Niepoprawny wybór")
    exit()

logging.debug(f"Wynik: {result}")

print(f"Wynik to {result:.2f}")

logging.debug("Koniec programu")