# 00 — Audyt archiwum i metoda rekonstrukcji

**Status:** źródłowy audyt zakresu; wykonany 2026-12-21.

## 1. Materiał wejściowy

Podstawą jest plik P2P_60-24_ARCHIWUM_WYSELEKCJONOWANE.zip, utworzony z eksportu rozmów ChatGPT z 2026-12-18. Test integralności ZIP zakończył się wynikiem testzip() = None — nie wykryto uszkodzonego elementu archiwum.

Wewnątrz znajdują się rozmowy w oryginalnych shardach eksportu, indeks rozmów, raport selekcji, metadane plików Biblioteki i dostępne bajty plików.

## 2. Liczby potwierdzone w raporcie selekcji

| Miara | Wynik |
|---|---:|
| Rozmowy w całym eksporcie źródłowym | 2 896 |
| Rozmowy zachowane w selekcji P2P | 859 |
| Selekcja bezpośrednia (direct_body_or_title) | 818 |
| Selekcja kontekstowa (contextual_p2p_title) | 41 |
| Rekordy metadanych Biblioteki | 105 |
| Pliki z bajtami w eksporcie | 97 |
| Rekordy bez bajtów .dat | 8 |
| Wiadomości z niepustym tekstem wydobyte z zachowanych rozmów | 6 911 |
| Łączna liczba znaków wydobytego tekstu | 15 130 063 |

**Ważne:** 41 rozmów contextual_p2p_title to rozmowy zachowane na podstawie kontekstowego tytułu. Nie oznacza to automatycznie, że wszystkie są błędne lub nieistotne. Należy je oceniać w kontekście treści.

Zakres dat zachowanych rozmów: **2023-02-19 — 2026-12-18 UTC**. Rozkład roczny według raportu: 2023: 1; 2024: 3; 2025: 76; 2026: 779.

## 3. Co oznacza „859 rozmów”

To nie jest pełny eksport wszystkich 2 896 rozmów. Jest to selekcja przygotowana według bezpośrednich odniesień do P2P 60-24, OneClick, RealBond, Genesis QR, Trust Line DAG, Microkernel oraz tematów powiązanych z architekturą, ontologią, modułami, węzłami, zaufaniem, agentami i dokumentacją.

Dlatego najwcześniejsza znaleziona rozmowa z lutego 2023 r. jest **najwcześniejszym punktem w tej selekcji**, a nie dowodem, że projekt nie miał wcześniejszej genezy.

## 4. Metoda ekstrakcji

- Rozmowy zostały odczytane z plików JSON.
- Wiadomości z tekstem zostały uporządkowane według znaczników czasu.
- Zachowano tytuł, conversation ID, shard źródłowy, datę, liczbę wiadomości i liczbę znaków.
- Pełna lista znajduje się w CONVERSATION_INDEX.csv w pakiecie źródłowym.
- Metadane plików Biblioteki zestawiono z faktyczną obecnością bajtów i typem wykrytym na podstawie zawartości, a nie wyłącznie deklarowanego rozszerzenia.

## 5. Zasady oceny dowodów

| Klasa | Znaczenie |
|---|---|
| SOURCE | Bezpośrednio odnaleziona treść źródłowa. |
| USER_INTENT | Jawna intencja, wymaganie lub korekta użytkownika. |
| ASSISTANT_DRAFT | Propozycja/tekst wygenerowany przez asystenta; nie jest sam przez się decyzją. |
| EXTERNAL_REVIEW | Materiał Claude/Gemini/Copilot lub innego audytora; wymaga niezależnej weryfikacji. |
| DECISION | Kierunek przyjęty wyraźnie przez człowieka albo potwierdzony późniejszym artefaktem. |
| IMPLEMENTED | Zmiana widoczna w repozytorium. |
| VERIFIED | Wynik testu/CI/logu przypięty do konkretnego SHA i środowiska. |
| HISTORICAL | Poprzedni wariant, który nie musi być aktualny. |
| OPEN | Brak wystarczających dowodów lub sprzeczne źródła. |

Nie awansuję propozycji asystenta do decyzji tylko dlatego, że została opisana szczegółowo.

## 6. Ograniczenia i braki

1. Wydobyta i zindeksowana selekcja obejmuje 859 z 2 896 rozmów eksportu. Cały tekst tych 859 rozmów został przetworzony maszynowo i udostępniony do wyszukiwania; pogłębiona analiza merytoryczna objęła kluczowe wątki i artefakty, nie każdą wiadomość w każdej rozmowie. Pozostałe 2 037 rozmów nie zostały semantycznie przejrzane w tej rekonstrukcji.
2. Osiem pozycji Biblioteki ma metadane, ale nie ma odpowiadających bajtów .dat. Są to dwa archiwa bootstrap System Buildera, plik SESSION BOOTSTRAP — NOWY ROZDZIAŁ.md, archiwum Windows Node oraz cztery grafiki.
3. Wśród 97 dołączonych plików wykryto jeden plik o sygnaturze OpenPGP Secret Key. Nie został skopiowany do dokumentacji ani do katalogu publicznego. Jeśli to aktywny klucz prywatny, należy go potraktować jako potencjalnie ujawniony i rozważyć rotację. Nie umieszczono jego nazwy, identyfikatora, skrótu ani zawartości w repozytorium.
4. Metadane Biblioteki mówią, kiedy plik został dodany/utworzony w Bibliotece, a niekoniecznie kiedy powstała jego pierwsza wersja.
5. Wklejony HTML Wklejony tekst(20261221-184133).txt został dodany 2026-12-21. Wewnątrz ma dane przykładowe i opis interfejsu; data dodania nie jest dowodem daty pierwotnego projektu.
6. Nie wszystkie obrazy i pliki binarne zostały semantycznie rozpoznane; katalog podaje ich typ i rozmiar.
7. Niektóre źródła są szkicami lub podsumowaniami AI. Nie są automatycznie kanoniczne.

## 7. Zasada dalszej aktualizacji

Rekonstrukcja jest żywym indeksem, nie zamkniętym wyrokiem. Nowe źródła powinny być dopisywane z datą, ID, typem źródła, relacją do wcześniejszej wersji i statusem. Sprzeczność pozostaje widoczna, dopóki człowiek jej nie rozstrzygnie.
