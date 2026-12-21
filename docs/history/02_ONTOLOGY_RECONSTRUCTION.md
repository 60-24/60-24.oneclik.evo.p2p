# 02 — Rekonstrukcja ontologii P2P 60-24

**Status:** synteza historyczna i słownik roboczy. Nie jest zatwierdzoną nową wersją ontologii kanonicznej.

## 1. Po co ontologia

Projekt używa pojęć, które łatwo pomylić: węzeł, osoba, agent, połączenie, relacja, tożsamość, reputacja, zaufanie, dowód, kontrakt, moduł i kernel. Ontologia ma ustalić, jakie byty istnieją, jakie mają właściwości, jakie relacje zachodzą między nimi, jakie zdarzenia zmieniają stan i które reguły są niezmienne.

## 2. Hierarchia podstawowa

Odnaleziona Konstytucja (wewnętrzny nagłówek v0.2.5, 2025-04-21) ustawia porządek:

~~~text
CZŁOWIEK → RELACJA → POTRZEBA → ŚRODOWISKO
~~~

- **Człowiek** jest podmiotem, nie kontem ani adresem sieciowym.
- **Relacja** jest więzią między podmiotami, z historią, kontekstem i odpowiedzialnością.
- **Potrzeba** nadaje interakcji cel: co jest potrzebne, oferowane lub uzgadniane.
- **Środowisko** dostarcza kontekstu geograficznego, kulturowego, czasowego i technicznego.

Kolejność ma chronić człowieka przed podporządkowaniem algorytmowi, sieci lub lokalizacji.

## 3. Prymitywy OmniKernel

Konstytucja opisuje pięć pojęć absolutnych:

| Prymityw | Znaczenie ontologiczne | Nie mylić z |
|---|---|---|
| Identity | tożsamość bytu | adresem sieciowym, reputacją |
| Trust | relacyjna i dynamiczna ocena zaufania | uwierzytelnieniem, uprawnieniem |
| Signal | komunikat z nadawcą, czasem i treścią | samym połączeniem transportowym |
| State | stan bytu i jego historia | chwilowym widokiem UI |
| Time | porządek zdarzeń i zmian | datą dodania pliku |

OmniKernel jest fundamentem semantycznym w Konstytucji. Nie należy go automatycznie utożsamiać z późniejszym Microkernel v0.1, który jest minimalnym komponentem wykonawczym.

## 4. Główne byty

| Byt | Robocza definicja |
|---|---|
| Human | osoba zachowująca suwerenność nad swoim uczestnictwem i węzłem |
| Node | lokalna instancja uczestnicząca w sieci, z identyfikatorem, runtime i zasobami |
| Agent | aktor programowy wykonujący określoną logikę lub zadanie |
| Identity | trwały identyfikator bytu / kryptograficzny dowód klucza |
| Relation | semantyczna więź między bytami |
| Need | potrzeba lub cel działania/interakcji |
| Environment | kontekst miejsca, czasu, kultury, zasobów i warunków |
| Event | dyskretne zdarzenie ze źródłem i czasem |
| Evidence | materiał wspierający lub podważający twierdzenie |
| Claim | twierdzenie o świecie lub systemie |
| Model | prowizoryczna reprezentacja interpretująca dane |
| Rule | reguła oceny lub zachowania z zakresem i wersją |
| Contract | jawna granica odpowiedzialności i oczekiwanego zachowania |
| Module | jednostka funkcjonalna, możliwie single-purpose |
| Kernel | minimalna warstwa infrastrukturalna/runtime |
| System Builder | niezależny system/metoda budowania i ewolucji systemów |

## 5. Rozróżnienia krytyczne

### Połączenie ≠ relacja
Połączenie jest faktem technicznym: dwa endpointy wymieniły dane. Relacja jest faktem semantycznym/społecznym: istnieje więź, kontekst, historia i ewentualna odpowiedzialność. Połączenie może być jednorazowe; relacja może istnieć bez aktywnego połączenia.

### Tożsamość ≠ uwierzytelnienie ≠ zaufanie ≠ autoryzacja
- Identity: do jakiego klucza/identyfikatora odnosimy komunikację.
- Authentication: czy druga strona dowiodła posiadania właściwego klucza.
- Trust: jak oceniam relację z tym bytem w danym kontekście.
- Authorization: na co wyrażono zgodę i jakie działanie jest dozwolone.

Udane uwierzytelnienie nie oznacza automatycznie zaufania ani zgody na działanie.

### Node ≠ Agent
Node jest środowiskiem/uczestnikiem infrastrukturalnym. Agent jest wykonawcą określonej logiki. Jeden node może hostować wiele agentów/modułów.

### Claim ≠ Evidence ≠ Fact ≠ Model
Claim to twierdzenie. Evidence to materiał wspierający lub falsyfikujący. Fact to twierdzenie uznane po walidacji w określonym zakresie. Model jest interpretacją, która pozostaje prowizoryczna.

### TrustMetric ≠ TrustStatus
TrustMetric jest miarą obliczeniową. TrustStatus jest decyzją człowieka o statusie więzi; system nie powinien automatycznie jej unieważniać.

### Kernel ≠ cały system
Kernel zapewnia minimalne mechanizmy współpracy. Moduły dostarczają funkcje domenowe. System Builder opisuje, jak budować i weryfikować systemy.

## 6. Podstawowe relacje

~~~text
Human --operates--> Node
Node --has--> Identity
Node --hosts--> Agent / Module
Human --forms--> Relation --in_context_of--> Environment
Need --motivates--> Interaction
Interaction --emits--> Event
Event --supported_by--> Evidence
Evidence --supports_or_refutes--> Claim
Rule --evaluates--> Event / Evidence / Relation
TrustMetric --derived_from--> Relation history + Evidence + Context
Human --controls--> TrustStatus
Module --implements--> Contract
Kernel --routes--> Event
System Builder --produces/validates--> System specifications and artifacts
~~~

Proces interpretacyjny:

~~~text
INTENCJA / POTRZEBA
    ↓
RELACJA I KONTEKST
    ↓
ZDARZENIE
    ↓
DOWÓD / PROVENANCE
    ↓
WALIDACJA REGUŁĄ
    ↓
ZMIANA STANU / PROPOZYCJA
    ↓
DECYZJA CZŁOWIEKA (gdy dotyczy praw lub nieodwracalnego działania)
~~~

## 7. RealBond, Trust Line, Genesis i Dunbar

**RealBond** opisuje zapis zobowiązania i historii relacji, a nie klasyczny blockchain ani giełdę. Wczesny dokument używa również metafory „weksla” i kwot PLN; to wymaga oddzielenia od późniejszych wykluczeń płatności i instrumentów finansowych. W aktualnej wizji nie należy przedstawiać RealBond jako systemu płatniczego ani gwarancji finansowej.

**Trust Line DAG** modeluje kierunkowe relacje zaufania, które mogą tworzyć wiele ścieżek odpowiedzialności. Zaufanie A→B nie implikuje B→A.

**Genesis / Proof of Meeting** ma potwierdzać fakt spotkania/aktu zaproszenia, a nie moralną wartość osoby. QR jest historycznie wskazaną metodą; nie jest automatycznie pełnym mechanizmem tożsamości ani zaufania.

**Dunbar 5/15/50** opisuje trzy kręgi relacji: do 5, 15 i 50 osób. To założenie modelu społecznego, nie twardy limit techniczny.

## 8. Ontologia i graf

Materiały Graph Engineering (GE-0.2, 26.08.2026) wprowadzają kierunek:

~~~text
Ontology → Graph → Contracts → Architecture → Interfaces → Tests
→ Code → Runtime → Evidence → Learning → Graph evolution
~~~

Graf opisuje byty i relacje architektoniczne; kod jest jedną z implementacji. Zmiana semantyki węzła lub krawędzi powinna mieć ślad w kontraktach i testach. Artefakty źródłowe: GRAPH_ENGINEERING.md, P2P_GRAPH.jsonld, AGENT_PROTOCOL.md.

## 9. Inwarianty terminologiczne

- Identity nie jest reputacją.
- Połączenie nie jest relacją.
- Uwierzytelnienie nie jest zaufaniem.
- TrustMetric nie jest TrustStatus.
- Model nie jest prawdą absolutną.
- Node nie jest Agentem.
- Kernel nie jest centralną władzą.
- System Builder nie jest P2P runtime.
- Claim nie jest Evidence.
- Specyfikacja nie jest implementacją.
- Test nie jest dowodem bez komendy, środowiska i SHA.

## 10. Granice tego dokumentu

To rekonstrukcja terminologii z różnych dat. Nie wszystkie terminy mają zatwierdzoną, jednolitą definicję. OmniKernel, Microkernel, Kernel-DNA, SFO, SEE, TAL, AIRN, OMF, ACCE, TrustGraph i RealBond zmieniały zakres. Zanim zostaną wpisane do kanonicznej ontologii w katalogu ontology/, potrzebują wersjonowanego słownika, relacji supersedes i jawnego zatwierdzenia człowieka.
