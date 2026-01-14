class Results:
    def analyze(self, value: str) -> list:
        results = []

        results.append("Tühi: jah" if value == "" else "Tühi: ei")
        results.append("Algab suure tähega: jah" if value[:1].isupper() else "Algab suure tähega: ei")
        results.append("Sisaldab numbrit: jah" if any(c.isdigit() for c in value) else "Sisaldab numbrit: ei")
        results.append("Üks sõna" if len(value.split()) == 1 else "Mitu sõna")
        results.append("Palindroom: jah" if value.lower() == value.lower()[::-1] and value != "" else "Palindroom: ei")

        try:
            number = float(value)
            is_int = number.is_integer()

            if is_int:
                n = int(number)
                results.append("Täisarv")
                results.append("Paaris" if n % 2 == 0 else "Paaritu")
                results.append("Jagub kolmega" if n % 3 == 0 else "Ei jagu kolmega")
                results.append("Ümmargune" if str(n).endswith(("0", "5")) else "Ei ole ümmargune")
            else:
                results.append("Murdarv")
                results.append("Paaris / paaritu: ei kehti")
                results.append("Jagub kolmega: ei kehti")
                results.append("Ümmargune: ei kehti")

            results.append("Positiivne" if number > 0 else "Negatiivne" if number < 0 else "Null")

        except ValueError:
            results.append("Pole number")
            results.append("Paaris / paaritu: ei kehti")
            results.append("Positiivne / negatiivne: ei kehti")
            results.append("Täisarv / murdarv: ei kehti")
            results.append("Jagub kolmega: ei kehti")
            results.append("Ümmargune: ei kehti")

        return results
