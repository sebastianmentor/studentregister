# 🎓 Projekt: Studentregister med typ-hints, mypy och pytest

## 📘 Syfte
I det här projektet ska du utöka ett litet **studentregister** i Python som lagrar studenter och deras betyg.  
Syftet är att **förstå och använda typ-hints**, **statisk typkontroll (mypy)** samt **enhetstester (pytest)**.  

Du kommer att se hur dessa verktyg hjälper till att:
- skriva **tydligare och mer robust kod**  
- **upptäcka buggar innan körning**  
- **testa** funktionalitet automatiskt


## 🧩 Projektstruktur

```

studentregister/
│
├── student.py
├── registry.py
├── statistics.py
├── main.py
├── requirements.txt
├── test_student.py
├── test_registry.py
└── test_statistics.py

````

---

## 🧠 Uppgift

### 1️⃣ Förstå koden
Läs igenom filerna i projektet och försök förstå vad varje modul gör:
- `student.py` – representerar en student och beräknar medelbetyg  
- `registry.py` – hanterar en lista av studenter  
- `statistics.py` – beräknar klassens genomsnitt  
- `main.py` – kör programmet  

---

### 2️⃣ Installera och kör projektet
Installera de verktyg som behövs:
```bash
pip install -r requirements.txt
````

Kör sedan programmet:

```bash
python main.py
```

Du ska se något liknande:

```
Alla studenter:
 - Anna: [4.0, 3.5, 5.0] (snitt 4.17)
 - Björn: [2.0, 3.0, 4.0] (snitt 3.00)
 - Cecilia: [5.0, 5.0, 4.5] (snitt 4.83)

Klassens genomsnitt: 4.00
```

---

### 3️⃣ Lägg till typ-hints

Gå igenom all kod och se till att **alla funktioner och metoder har typ-hints**.
Exempel:

```python
def get_student(self, name: str) -> Optional[Student]:
```

✅ Kontrollera sedan med:

```bash
mypy studentregister/
```

Om allt är rätt får du:

```
Success: no issues found in 5 source files
```

---

### 4️⃣ Testa din kod med pytest

Kör alla tester:

```bash
pytest
```

✅ Om allt fungerar ska du se något liknande:

```
=========================== test session starts ============================
collected 5 items
tests/test_student.py .....                                        [100%]
=========================== 5 passed in 0.02s ============================
```

---

### 5️⃣ Skapa ett medvetet fel

För att se hur mypy fungerar, ändra t.ex. i `registry.py`:

```python
def add_student(self, student: str) -> None:
    self.students.append(student)
```

Kör sedan:

```bash
mypy studentregister/
```

❌ Du bör få ett felmeddelande som:

```
error: Argument 1 to "append" of "list" has incompatible type "str"; expected "Student"
```

Diskutera:

* Vad upptäckte mypy?
* Hade felet märkts vid körning?
* Varför är statisk typkontroll värdefull?

---

### 6️⃣ Lägg till egna tester

Skriv minst **ett nytt test** i någon av filerna i `tests/`-mappen.

Förslag:

* Testa att `get_student()` returnerar `None` om studenten inte finns.
* Testa att en student utan betyg får snitt `0.0`.
* Testa `class_average()` med bara en student.

---

## 🧪 Extra uppgift (för den som vill)

* Lägg till en funktion i `registry.py` som tar bort en student.
* Lägg till typ-hints, skriv ett pytest-test och verifiera med mypy.
* Bonus: använd `assert isinstance(...)` i testet för att kontrollera typ.

---


## 🧭 Lärandemål

Kunna:

* använda **typ-hints** i Python
* förstå **statisk typkontroll** med `mypy`
* skriva **enhetstester** med `pytest`
* förklara hur dessa tre verktyg stärker kvaliteten i Pythonprojekt

---

## 💡 Tips

* I VS Code kan du installera **mypy**-plugin för att få typfel markerade direkt.
* Kör `pytest -v` för mer detaljerad testutdata.
* Lägg till `--max-line-length=88` om du använder `black` för kodformatering.
