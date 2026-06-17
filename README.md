# Analiza Wynagrodzeń w Polsce - Projekt Języki obiektowe I (Python)

## 1. Skład zespołu oraz role w projekcie

| Imię i nazwisko | Rola | Numer albumu |
|---|---|---|
| Bartosz Nowakowski | Backend (Flask, baza danych), Analiza danych, wizualizacja | 141961 |
| Wiktoria Parchańska | Frontend (szablony, stylizacja, ux) | 137784 |

## 2. Opis tematyki projektu

Tematem projektu jest **analiza wynagrodzeń brutto w Polsce** w latach 2015–2023. Dane statystyczne pochodzą z Głównego Urzędu Statystycznego (GUS) i obejmują średnie wynagrodzenia brutto w podziale na:   

- województwa (8 województw),   
- sektory gospodarki (7 sektorów: Informacja i komunikacja, Finanse i ubezpieczenia, Przemysł, Budownictwo, Handel i naprawy, Edukacja, Ochrona zdrowia),   
- lata (2015–2023).   

## 3. Cel realizacji projektu

Celem projektu jest:   
   
1. Analiza rzeczywistych danych statystycznych GUS dotyczących poziomu wynagrodzeń w Polsce.   
2. Identyfikacja trendów, różnic regionalnych i sektorowych w wynagrodzeniach.   
3. Wizualizacja wyników analizy w postaci wykresów i tabel.   
4. Prezentacja wyników na stronie internetowej opartej o framework Flask z systemem logowania.   

## 4. Opis realizacji i sposób osiągnięcia celu projektowego

Projekt został zrealizowany w dwóch częściach:

### Część 1 - Analiza danych
- Pobranie i przygotowanie danych z GUS w formacie CSV.   
- Obliczenie statystyk opisowych (średnia, mediana, odchylenie standardowe, minimum, maksimum).   
- Analiza wynagrodzeń w podziale na lata, sektory i województwa.   
- Wyliczenie dynamiki wzrostu wynagrodzeń rok do roku.   
- Stworzenie wizualizacji: wykresy liniowe (trend), słupkowe (sektory, województwa), dynamika wzrostu.   

### Część 2 - Aplikacja webowa (Flask)
- Stworzenie aplikacji Flask z systemem rejestracji i logowania użytkowników.
- Baza danych SQLite z tabelą użytkowników (hasła hashowane algorytmem Werkzeug).
- Treść raportu analitycznego dostępna wyłącznie po zalogowaniu.
- Responsywny interfejs oparty o Bootstrap 5 z ciemnym motywem kolorystycznym.

## 5. Opis zadań projektowych, stosu technologicznego i sposobu ich realizacji

### Stos technologiczny

| Technologia | Zastosowanie |
|---|---|
| Python 3.x | Język programowania |
| Flask | Framework webowy |
| Flask-Login | Obsługa sesji i autoryzacji |
| Flask-SQLAlchemy | ORM do bazy danych |
| Flask-WTF | Obsługa formularzy z tokenem CSRF |
| SQLite | Baza danych |
| Pandas | Analiza danych |
| Chart.js | Interaktywne wykresy w przeglądarce |
| Matplotlib + Seaborn | Wizualizacja danych (moduł legacy) |
| Bootstrap 5 | Stylizacja interfejsu |
| HTML/CSS/JS/Jinja2 | Szablony i zasoby statyczne |

### Zadania projektowe

1. **Przygotowanie danych** - plik CSV z danymi o wynagrodzeniach (504 rekordy) w `source/data/wynagrodzenia.csv`.
2. **Warstwa repozytoriów** (`source/repositories/`) - dostęp do CSV (z cache) i do bazy danych użytkowników.
3. **Warstwa serwisów** (`source/services/`) - logika analizy (`analysis_service.py`), orkiestracja raportu (`report_service.py`) oraz wykresy legacy (`chart_service.py`).
4. **Model bazy danych** (`source/models.py`) - model użytkownika z hashowaniem haseł.
5. **Aplikacja Flask** (`source/__init__.py` - fabryka `create_app()`) - rejestracja blueprintów, formularzy, filtrów i handlerów błędów.
6. **Widoki i API** (`source/views/`, `source/api/`) - widoki HTML (logowanie, rejestracja, raport) oraz endpoint JSON `/api/report` zasilający wykresy.
7. **Szablony HTML i zasoby statyczne** - szablony Jinja2 (`source/templates/`), style CSS i skrypty JS (`source/static/`).

## 6. Wnioski i możliwości dalszego rozwoju

### Wnioski z analizy danych
- Średnie wynagrodzenia brutto w Polsce rosły systematycznie w latach 2015–2023.
- Najwyższe wynagrodzenia odnotowano w sektorze IT (Informacja i komunikacja) oraz Finanse i ubezpieczenia.
- Województwo mazowieckie znacząco przewyższa pozostałe regiony pod względem poziomu wynagrodzeń.
- Dynamika wzrostu wynagrodzeń przyspieszała od 2020 roku, co koreluje z inflacją i polityką płacową.
- Największe różnice regionalne widoczne są między województwem mazowieckim a lubelskim.

### Możliwości dalszego rozwoju
- Rozszerzyć dane o wszystkie 16 województw.
- Dodać filtrowanie i interaktywne wykresy (np. Plotly).
- Uwzględnić wynagrodzenia netto po odliczeniu podatków i składek.
- Dodać porównanie z inflacją (wynagrodzenia realne).
- Zaimplementować role użytkowników (admin, analityk).
- Dodać eksport raportów do PDF.
- Wdrożyć aplikację na serwer produkcyjny (np. Heroku, PythonAnywhere).

## 7. Bibliografia

1. Główny Urząd Statystyczny, *Bank Danych Lokalnych*, https://bdl.stat.gov.pl/ [dostęp: 2025]
2. Główny Urząd Statystyczny, *Przeciętne miesięczne wynagrodzenia brutto w gospodarce narodowej*, https://stat.gov.pl/obszary-tematyczne/rynek-pracy/pracujacy-zatrudnieni-wynagrodzenia-koszty-pracy/ [dostęp: 2025]
3. Pallets Projects, *Dokumentacja Flask*, https://flask.palletsprojects.com/ [dostęp: 2025]
4. Pandas Development Team, *Dokumentacja Pandas*, https://pandas.pydata.org/docs/ [dostęp: 2025]
5. Hunter J.D., *Matplotlib: A 2D Graphics Environment*, Computing in Science & Engineering, 2007
6. Waskom M., *Seaborn: Statistical Data Visualization*, Journal of Open Source Software, 2021
7. Bootstrap Team, *Dokumentacja Bootstrap 5*, https://getbootstrap.com/docs/5.3/ [dostęp: 2025]

---

## Uruchomienie projektu

### Lokalnie (z venv)

```bash
# 1. Utwórz środowisko i zainstaluj zależności
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt

# 2. Skonfiguruj zmienne środowiskowe
cp .env.example .env
# (edytuj .env i ustaw stały SECRET_KEY)

# 3. (opcjonalnie) utwórz konto testowe
flask --app wsgi.py seed-user --username demo --password demo123

# 4. Uruchom aplikację
python wsgi.py
# albo:
flask --app wsgi.py run

# 5. Otwórz w przeglądarce
# http://127.0.0.1:5000
```

### W kontenerze Docker

```bash
cp .env.example .env
docker compose up --build
```

Aplikacja dostępna pod `http://localhost:8000`.

### Testy

```bash
pytest
```

## Struktura projektu

```
wsgi.py                       # Punkt wejścia WSGI
source/
  __init__.py                 # create_app() - fabryka aplikacji
  config.py                   # Konfiguracja
  extensions.py               # db, login_manager, migrate
  models.py                   # Model User
  forms.py                    # Formularze WTForms
  filters.py                  # Filtry Jinja (PLN)
  errors.py                   # Handlery 404/500
  cli.py                      # Polecenia flask CLI (seed-user)
  repositories/               # Warstwa dostępu do danych
    user_repository.py        # DB
    salary_repository.py      # CSV (z cache)
  services/                   # Warstwa logiki
    analysis_service.py       # Statystyki
    chart_service.py          # Wykresy (legacy, niewykorzystywane przez UI)
    report_service.py         # Orkiestracja (z cache)
  views/                      # Blueprinty HTML
    main.py, auth.py
  api/                        # Blueprint JSON
    report_api.py             # GET /api/report
  static/
    css/main.css, css/report.css
    js/main.js, js/report.js
    favicon.svg
  templates/
    base.html, index.html, login.html, register.html, report.html
    errors/403.html, errors/404.html, errors/500.html
  data/wynagrodzenia.csv

tests/                        # Testy pytest
```

Przy pierwszym uruchomieniu baza danych SQLite zostanie utworzona automatycznie.

