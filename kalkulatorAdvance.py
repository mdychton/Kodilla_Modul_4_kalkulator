import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("kalkulatorAdvance.log", encoding="utf-8")]),  # zapis do pliku, usuniecie polskich znakow])                                  # wyświetlanie na konsoli, 


def get_numbers():
    values = input("Podaj liczby oddzielone spacją: ")
    return [float(x) for x in values.split()]

operation = input(
    "Podaj działanie: 1 Dodawanie, 2 Odejmowanie, 3 Mnożenie, 4 Dzielenie: "
)

logging.info(f"Wybrana operacja: {operation}")

numbers = get_numbers()

if len(numbers) < 2:
    print("Podaj co najmniej 2 liczby")
    exit()

logging.debug(f"Wczytane liczby: {numbers}")

if operation == "1":
    logging.info(f"Dodaję {numbers}")
    result = sum(numbers)

elif operation == "2":
    logging.info(f"Odejmuję {numbers}")
    result = numbers[0]
    for n in numbers[1:]:
        result -= n

elif operation == "3":
    logging.info(f"Mnożę {numbers}")
    result = 1
    for n in numbers:
        result *= n

elif operation == "4":
    logging.info(f"Dzielę {numbers}")
    result = numbers[0]
    for n in numbers[1:]:
        result /= n
else:
    print("Niepoprawny wybór operacji")
    logging.error("Niepoprawny wybór operacji - możliwe wartości: 1, 2, 3, 4")
    exit()

logging.info(f"Wynik: {result:.2f}")
print(f"Wynik to {result:.2f}")