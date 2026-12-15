# Inlämningsuppgift

---

## **Introduktion**

- Ett kundregister som lagrar två typer av kunder, sparar och läser fil, och avvisar ogiltig data. Koden ska vara din egen.

Inlämning 18 december, senast kl. 23:59. Redovisning samma dag, cirka 8–10 minuter. Betyg IG, G eller VG. Zip-fil eller länk till ett Git-repo, med all källkod och CSV-filen.

---

## **Specifikation**

Programmet ska kunna:

- Lägga till en kund.
- Ta bort en kund utifrån kund-id. Saknas id: ett tydligt meddelande, eller ingen åtgärd.
- Söka kunder på namn. Träff om namnet innehåller söktexten. Svaret är en lista. Ingen träff ger en tom lista.
- Lista alla kunder.
- Spara registret till fil.
- Läsa in registret från fil.

Textmeny eller ett `main`-skript.

---

## **Godkänt**

### **Customer**

- Basklass med minst `customer_id`, `name`, `email` och `city`.
- Minst två subklasser. Varje subklass har ett eget attribut.
- En metod i basklassen som subklasserna överskuggar, så att typen kan skiljas åt.
- `@property` på minst ett fält som valideras.
- `__str__` eller `__repr__`.

### **CustomerRegister**

- Äger kunderna. Ärver inte från `Customer`.
- Metoder för att lägga till, ta bort, söka på namn och lista alla.
- Spara till och läsa från CSV.

Koden delas i minst två egna moduler.

### **CSV**

Filen har en rubrikrad och kolumnen `customer_type`. Vid inläsning väljs subklass utifrån den kolumnen. `privat` och `företag` är de två typerna. Typen avgörs vid inläsning.

```csv
customer_type,customer_id,name,email,city,personal_id,org_number
privat,C001,Anna Holm,anna@exempel.se,Malmö,19900101-0001,
företag,C002,Nordform AB,info@nordform.se,Lund,,556000-0001
```

Eget attribut som inte gäller den typen lämnas tomt. Minst 10 kunder, båda typerna.

`try`/`except` runt läsning och skrivning. Saknas filen, eller är en rad ogiltig, ska programmet ge ett tydligt fel.

### **Ogiltig data**

- Tomt namn ger ett tydligt undantag. `ValueError` räcker.
- Ogiltig e-post ger ett tydligt undantag. Adressen ska innehålla `@` med text både före och efter. `ValueError` räcker.
- Samma kund-id två gånger ger en egen undantagsklass.

---

## **Väl Godkänt**

Allt för godkänt, och båda dessa. Båda ska gå att visa när programmet körs.

- Import och export i både CSV och JSON.
- Ett filter som kombinerar flera villkor samtidigt, till exempel stad och kundtyp.

---

## **Betygsgränser**

- **Godkänt:** specifikationen för G är genomförd och programmet går att köra.
- **Väl Godkänt:** kraven för G, plus båda delarna under Väl Godkänt.
- **Icke godkänt:** klasser, arv, att registret äger kunderna, undantag eller filhantering saknas, eller programmet går inte att köra.

---

## **Demonstration**

Vid redovisningen, med koden öppen:

1. Var arvet sitter, och att registret äger kunderna.
2. Lägga till, söka, spara och läsa.
3. Ett ogiltigt fall som fångas.
