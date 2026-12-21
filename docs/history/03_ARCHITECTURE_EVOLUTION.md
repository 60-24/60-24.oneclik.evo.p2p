# 03 — Ewolucja architektury: od dashboardu do minimalnego kernela

**Status:** historyczna rekonstrukcja wariantów. Nie jest specyfikacją do implementacji.

## 1. Główna zmiana

W pierwszych wariantach P2P 60-24 opisywano jako duży system funkcjonalny: społeczność, ogłoszenia, pożyczki/wymiana, reputacja, RealBond, governance, moduły dziedzinowe, AI i rozbudowany interfejs. Z czasem coraz wyraźniej pojawiała się zasada, że nie wszystkie te funkcje powinny znajdować się w rdzeniu.

~~~text
ROZBUDOWANY SYSTEM / DASHBOARD
  wiele funkcji i modułów w jednym obrazie
          ↓
RDZEŃ + MODUŁY NA ŻĄDANIE
  podstawowe usługi zawsze; domeny instalowane wtedy, gdy potrzebne
          ↓
MINIMALNY MICROKERNEL
  mechanizm zdarzeń i rejestr; semantyka w modułach
          ↓
SYSTEM BUILDER (ODRĘBNY PROJEKT)
  tworzenie, weryfikacja i ewolucja systemów
~~~

To nie jest proste „usunięcie funkcji”. To przeniesienie odpowiedzialności z jednego monolitycznego obrazu do małych, rozdzielonych i możliwych do niezależnego rozwoju elementów.

## 2. Etap rozbudowanego dashboardu

### p2p-dashboard-multilayer.html — 28.09.2026

Artefakt HTML (46 270 B) pokazuje dashboard, listę węzłów, RealBonds, moduły systemowe i ich status, reputację, kręgi Dunbara oraz synchronizację. To demonstrator interfejsu/konceptu. Nie jest dowodem, że wszystkie te moduły działały w runtime.

### Wklejony tekst(20261221-184133).txt — dodany 21.12.2026

Dokument ma 1003 linie HTML/JavaScript. W kodzie widać 16 modułów domenowych, m.in. ogłoszenia, wsparcie lokalne, ekologię, ROD, zdrowie, transport, edukację, zadania, gastronomię, sport, kulturę, innowacje, rolnictwo, turystykę, budownictwo i nieruchomości.

Widoki obejmują wyszukiwanie ofert, przepływ pożyczki, historię, mapę, profil, arbitraż, powiadomienia, moduły, OMF i governance. Zawiera przykładowe liczby, przykładowe transakcje, reputację, HPC/OFI i dane postaci demonstracyjnych.

**Status:** statyczny prototyp UI / wizualizacja koncepcji. Warto zachować jako źródło historyczne, ale nie wolno traktować danych, metryk, modułów, pożyczek, arbitrażu ani governance jako rzeczywistego stanu sieci.

## 3. Etap rdzeń + moduły on-demand

Odnaleziony w Bibliotece dokument przekazania „Naturtech P2P 60-24 · OneClick Evo”, datowany w treści na 10.04.2026, opisuje:
- stały rdzeń: network, trust, identity, loader, webnode;
- moduły domenowe instalowane just-in-time;
- rozproszony Module Registry;
- manifesty JSON;
- węzły patronackie;
- tryby Micro / Standard / Relay-Service;
- Go, BadgerDB, Ed25519, UDP 6024/6025 i HTTP 8024.

To ważny historyczny krok: funkcje domenowe nie są instalowane domyślnie. Dokument mówi o gotowości do implementacji, ale nie dostarcza sam przez się dowodu, że loader, registry, patroni czy cały stack zostały wdrożone i zweryfikowane.

## 4. Etap ontologiczno-grafowy

W 2026 r. powstają materiały SFO, SEE, Kernel-DNA, TAL, AIRN, Evidence, Graph Engineering i JSON-LD. W tych modelach Kernel bywa jeszcze szeroki: identity, state, events, contracts, capabilities, resources, evidence, reputation i networking.

To architektura referencyjna / koncepcyjna. Nie należy jej bezpośrednio utożsamiać z kodem repozytorium.

## 5. Etap minimalnego Microkernel v0.1

W rozmowie z 17.07.2026 (6a5a6368-c9d0-83eb-aa5e-b9260ec4e592) pojawia się radykalna redukcja. Zamiast implementować w jądrze funkcje domenowe, kernel ma udostępniać mechanizm przekazywania zdarzeń.

Minimalna forma proponowana w rozmowie:

~~~text
Microkernel = Event Bus + Registry
publish(event)
subscribe(event_type, handler)
~~~

Kernel nie powinien znać AI, Trust, P2P, Storage, Consensus, Authentication ani Lifecycle jako domen. Moduły realizują te funkcje, reagując na zdarzenia.

Dokument Microkernel-v0.1-podsumowanie-1.md z 17.12.2026 powtarza model EventBus + Registry i zaznacza, że kod kernela nie został jeszcze wygenerowany. Zatem:
- Microkernel v0.1 — specyfikacja/kierunek;
- Python/TCP Node — istniejący runtime repozytorium;
- dashboard HTML — prototyp UI;
- stary UDP 6024 — osobny historyczny prototyp/ścieżka.

To cztery różne artefakty/poziomy, nie jedna implementacja.

## 6. Rozbieżności transportu i języka

| Wariant | Źródło / okres | Status w rekonstrukcji |
|---|---|---|
| Go + BadgerDB + UDP 6024/6025 + HTTP 8024 | Naturtech handoff 10.04.2026 | historyczny plan/propozycja; nie obecny runtime main |
| Go + UDP 6024, MiniKernel/P2P-MK | stare prototypy i materiały 2026 | historyczny prototyp; konkretna awaria i źródła wymagają odzyskania |
| Go + libp2p | niektóre materiały Graph Engineering / propozycje | wariant referencyjny/propozycja; nie obecny runtime |
| Python + TCP + HELLO/WELCOME/AUTH + Ed25519 | repozytorium P2P, commit 9410b7457d0266bae9e7b95a5da0b669cde5710e (29.10.2026) | potwierdzony stan implementacji w tym SHA |

Transport jest adapterem technicznym; zmiana transportu nie powinna bez decyzji zmieniać ontologii ani semantyki relacji.

## 7. Co oznacza minimalny kernel

Minimalny kernel powinien mieć małą odpowiedzialność, stabilny kontrakt i małą powierzchnię błędu. Moduły są odpowiedzialne za semantykę i funkcje domenowe. System Builder pomaga tworzyć te moduły/systemy, a nie staje się wbudowanym menedżerem wszystkich funkcji P2P.

**Minimalizować fundament, nie redukować celu systemu.**

## 8. Granice dowodowe

- Dashboard nie jest runtime.
- Specyfikacja nie jest kodem.
- Szkielet pliku nie jest działającą funkcją.
- Plan „gotowy do implementacji” nie jest dowodem testów.
- Prototyp UDP nie jest aktualnym runtime TCP.
- Runtime TCP nie oznacza, że pełny TrustGraph/RealBond/Genesis jest już zaimplementowany.
