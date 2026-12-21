# 08 — Wizja ekosystemu, zakres i granice produktu

**Status:** synteza kierunku potwierdzonego w bieżącej pracy projektowej (21.12.2026). Nie jest specyfikacją implementacyjną.

## 1. Cel P2P 60-24 OneClick Evo

P2P 60-24 ma być zdecentralizowanym ekosystemem relacji, zaufania i współpracy ludzi. Technologia jest fundamentem umożliwiającym bezpośrednią komunikację i zachowanie lokalnej kontroli, a nie celem samym w sobie.

Wartość systemu nie wynika z globalnego rankingu użytkowników ani z tokena. Powstaje z historii rzeczywistych relacji, zdarzeń, dowodów, dobrowolnych zobowiązań i odpowiedzialności.

## 2. OneClick i Evo

- **OneClick** oznacza minimalizację drogi od intencji człowieka do użytecznego działania w sieci. Nie oznacza pominięcia uwierzytelnienia, zgody, kontroli człowieka ani zasad zaufania.
- **Evo** oznacza kontrolowaną ewolucję: możliwości mogą być rozszerzane modułami wtedy, gdy są potrzebne, bez rozbudowywania podstawowego rdzenia.
- Użytkownik ma otrzymać możliwie prostego klienta. Docelowo klient i serwer/węzeł mogą działać na jednym urządzeniu.
- System ma być możliwie wieloplatformowy i działać w środowiskach użytkownika końcowego.
- Pierwszy cel użytkowy to łatwe uruchomienie węzła i pierwsze połączenie z innym węzłem. Docelowo komunikacja obejmuje także wiadomości/czat wewnątrz utworzonej sieci. To cele produktu, nie twierdzenie, że cały przepływ jest już gotowy.

## 3. Warstwy ekosystemu

Poniższy podział jest mapą odpowiedzialności, a nie obowiązkowym stosem jednego procesu:

1. **Człowiek i intencja** — potrzeba, zgoda, decyzja i kontrola.
2. **Tożsamość i węzeł** — lokalna instancja, klucz, stan i zasoby.
3. **Relacja i zaufanie** — historia interakcji, poręczenie, kontekst i odpowiedzialność.
4. **Komunikacja** — transport, sygnały, sesje i protokół.
5. **Zdarzenia i dowody** — zapis tego, co się wydarzyło, pochodzenie danych i weryfikacja twierdzeń.
6. **Reguły i stan** — interpretacja zdarzeń, projekcja stanu i propozycje działań.
7. **Moduły i możliwości** — funkcje domenowe dołączane na żądanie.
8. **Interfejs OneClick** — prosty sposób wyrażenia potrzeby i zatwierdzenia działania.
9. **System Builder** — oddzielny mechanizm budowania, testowania i ewolucji systemów/modułów.

## 4. Granice zakresu P2P

Aktualny kierunek wyklucza:
- blockchain jako podstawę systemu;
- tokeny, mining, giełdę i wymianę tokenów;
- system płatniczy, operatora płatności lub rolę regulowanego operatora/KNF;
- obowiązkowy centralny serwer lub centralny punkt sterowania;
- centralny serwer treści;
- reklamowy model monetyzacji i monopolistyczną centralizację;
- obowiązek pracy węzła 24/7;
- obowiązkowe Docker/Kubernetes dla użytkownika końcowego.

„Gwarancja Zaufania Społecznego” jest gwarancją społeczną/relacyjną, nie gwarancją finansową. RealBond nie może być przedstawiany jako produkt inwestycyjny, token ani mechanizm płatniczy.

## 5. Zaufanie lokalne, nie globalny ranking

Zaufanie ma być lokalne, kierunkowe i zależne od relacji oraz kontekstu. Nie należy sprowadzać człowieka do jednego globalnego wyniku reputacji.

Reguły, które trzeba zachować w dalszej formalizacji:
- nowa relacja zaczyna od braku zaufania, a nie od domyślnego zaufania;
- TrustMetric (miara obliczeniowa) i TrustStatus (wola człowieka) są rozdzielone;
- system może obliczać, sygnalizować i proponować, ale nie może samoczynnie zerować lub odwoływać statusu relacji;
- zaufanie A→B nie implikuje zaufania B→A;
- reputacja jest historią czynów w określonym kontekście, a nie uniwersalną oceną człowieka.

## 6. AI jako uczestnik sieci

Docelowy kierunek obejmuje możliwość uczestnictwa AI jako rzeczywistego węzła/uczestnika sieci oraz komunikację wewnątrz P2P. AI nie może automatycznie utożsamiać się z człowiekiem ani przejmować jego tożsamości, decyzji lub TrustStatus.

To kierunek docelowy. Nie należy go przedstawiać jako funkcji już zaimplementowanej w aktualnym runtime.

## 7. Wspólna zasada systemowa: emergencja

P2P i System Builder mogą dzielić sposób myślenia o systemach: nie istnieje jeden poziom, który zawsze jest „najważniejszy”. Zachowanie całości powstaje ze współdziałania poziomów — człowieka, relacji, grupy, modułu, węzła, sieci i środowiska.

Analiza powinna obejmować poziom lokalny i całość, sprzężenia zwrotne, kontekst i czas, adaptację, skutki uboczne, dowody oraz minimalną interwencję, która rozwiązuje konkretny problem.

To wspólna metoda pracy, nie zależność architektoniczna między P2P i Builderem. W repozytorium istnieje również odrębny PR #42 z zasadami myślenia systemowego; ta rekonstrukcja nie zastępuje jego przeglądu.

## 8. Granica implementacyjna

Opis wizji nie oznacza, że wszystkie wymienione warstwy są obecne w kodzie. Aktualny runtime, specyfikacja Microkernel v0.1, stare prototypy UDP, demonstratory HTML i System Builder muszą być ewidencjonowane oddzielnie. Wymaganie staje się implementacją dopiero po kontrakcie, teście, kodzie i dowodzie przypiętym do konkretnego SHA.
