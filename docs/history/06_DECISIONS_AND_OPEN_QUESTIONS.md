# 06 — Rejestr kierunków, decyzji i otwartych kwestii

**Status:** rejestr rekonstrukcyjny. Wpisy historyczne nie zastępują formalnych ADR.

## 1. Kierunki mocno potwierdzone w późniejszych materiałach

| Kierunek | Znaczenie | Status w tej rekonstrukcji |
|---|---|---|
| Człowiek przed systemem | System ma wspierać człowieka; nie odwracać hierarchii | fundament w Konstytucji |
| Decentralizacja i lokalność | Brak obowiązkowej centralnej władzy; lokalne rozwiązania mają pierwszeństwo | fundament koncepcyjny |
| Zaufanie relacyjne | Zaufanie jest kontekstowe i kierunkowe, nie globalnym rankingiem | fundament koncepcyjny; implementacja częściowa/niepełna |
| Identity ≠ Trust | Kryptograficzna tożsamość nie daje automatycznie zaufania | potwierdzone w dokumentach i runtime boundary |
| Node ≠ Agent | Węzeł i agent mają odrębne role | reguła ontologiczna |
| Połączenie ≠ Relacja | transport nie tworzy automatycznie relacji społecznej | reguła ontologiczna |
| Minimalny kernel | Rdzeń powinien mieć najmniejszą odpowiedzialność, a funkcje domenowe należą do modułów | kierunek architektoniczny; Microkernel v0.1 nie jest zaimplementowany |
| P2P i Builder osobno | Oddzielne repozytoria, zakresy i cykle rozwoju | potwierdzone w dokumentach/handoffach |
| Evidence-first | Twierdzenia o stanie wymagają źródła, testu i dowodu | reguła inżynierska |
| Human approval | Decyzje konstytucyjne/architektoniczne nie są podejmowane samodzielnie przez AI | reguła współpracy |

## 2. Warianty historyczne / niepotwierdzone jako obecne

| Wariant | Skąd pochodzi | Dlaczego nie traktować jako aktualnego |
|---|---|---|
| Rozbudowany dashboard 16 modułów | HTML dodany 21.12.2026 | statyczny UI z przykładowymi danymi; nie dowód runtime |
| 16 funkcji/modułów zawsze widocznych | HTML dashboard | późniejszy kierunek minimalizuje rdzeń i dołącza moduły on-demand |
| Go + BadgerDB + UDP 6024/6025 + HTTP 8024 | Naturtech handoff 10.04.2026 | historyczny plan/prototyp; aktualny main jest Python/TCP |
| Go + libp2p | Graph Engineering i warianty | propozycja/referencja; nie aktualny transport |
| HappyCoin/HPC/OFI | wczesne szkice, ontologia TTL i dashboardy | nie należy utożsamiać z obecnym modelem trust; aktualna wizja wyklucza tokeny, mining, wymianę i system płatniczy |
| Pożyczki, arbitraż, płatne moduły, patroni | dashboard i Naturtech | przykłady historyczne; nie są potwierdzeniem zatwierdzonej funkcji produktu |
| DAO / kworum / progi reputacji | wczesne szkice i dashboard | wymagają odrębnej decyzji; nie są obecnym mechanizmem governance |
| Microkernel v0.1 EventBus + Registry | rozmowa 17.07 i podsumowanie 17.12.2026 | specyfikacja/kierunek; dokument wskazuje, że kod kernela nie powstał |

## 3. Potwierdzony stan implementacyjny P2P

Snapshot repozytorium main wskazany w historii repozytorium:

**9410b7457d0266bae9e7b95a5da0b669cde5710e** — 29.10.2026.

W tym stanie:
- Python;
- TCP transport adapter;
- HELLO/WELCOME/AUTH;
- Ed25519;
- NodeID = SHA-256 klucza publicznego;
- opcjonalne --trusted-keys i --voucher;
- limit ramki 64 KiB;
- zależność kryptograficzna cryptography.

To snapshot konkretnego SHA. Nie oznacza, że cały docelowy ekosystem (TrustGraph, RealBond, Genesis, moduły domenowe, Builder, Microkernel) jest już zaimplementowany.

## 4. Otwarte kwestie priorytetowe

### A. Dokumenty założycielskie
- Rozbieżność nazwy i wersji Konstytucji.
- Lokalizacja zatwierdzonego Statutu/Kodeksu i Manifestu.
- Synchronizacja Biblioteka ↔ repozytorium.

### B. Ontologia
- Wersjonowany słownik pojęć i relacji.
- Rozdzielenie OmniKernel, Kernel-DNA, Microkernel, SEE/SFO i runtime Node.
- Jednoznaczne statusy: canonical / reference / historical / research / deprecated.

### C. Architektura
- Czy EventBus + Registry jest ostatecznym zakresem Microkernel v0.1 i jaki jest kontrakt Registry?
- Jak kernel emituje/odbiera zdarzenia, jak wygląda izolacja modułów, uprawnienia i sandbox?
- Jak moduły są wersjonowane, podpisywane, instalowane i aktualizowane?

### D. Trust i RealBond
- Rozdzielenie TrustMetric, TrustStatus, reputacji, uwierzytelnienia i autoryzacji.
- Zgodność dawnych opisów RealBond jako „weksla” z późniejszym zakazem instrumentów finansowych/płatności.
- Weryfikacja, które mechanizmy TrustLine/Genesis/Proof-of-Meeting są aktualne i zatwierdzone.

### E. Implementacja
- Aktualny runtime Python/TCP nie jest Microkernel v0.1.
- Stary UDP 6024 prototyp wymaga odzyskania źródeł i analizy awarii.
- AI Bridge i komunikacja z AI jako rzeczywistym węzłem wymagają osobnych kontraktów i dowodów.
- Discovery, NAT traversal, relay, mesh i Internet-wide operation nie są potwierdzone przez minimalny runtime.

## 5. Zasada zamykania kwestii

~~~text
SOURCE → INTERPRETATION → HUMAN DECISION → ADR / SPEC
→ TEST → IMPLEMENTATION → EVIDENCE
~~~

Bez źródła lub SHA nie oznaczamy pozycji jako zweryfikowanej. Brak dowodu pozostaje OPEN, nie DONE.
