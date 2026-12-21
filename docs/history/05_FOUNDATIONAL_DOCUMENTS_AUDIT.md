# 05 — Audyt dokumentów założycielskich: Konstytucja, Statut, Manifest

**Status:** audyt dostępności źródeł; nie zmienia treści dokumentów założycielskich.

## 1. Dlaczego ten audyt jest konieczny

W rozmowach projektowych wielokrotnie pojawiają się Konstytucja, Statut/Kodeks i Manifest. Trzeba odróżnić:
- istnienie treści w rozmowie;
- szkic wygenerowany przez AI;
- plik w Bibliotece;
- dokument zatwierdzony przez człowieka;
- dokument kanoniczny w repozytorium.

**Założenie pracy:** warstwa założycielska — Konstytucja, Statut i Manifest — została już opracowana. Ten audyt nie proponuje tworzenia jej od nowa. Ma odzyskać pochodzenie, lokalizację, wersje i status konkretnych artefaktów. Brak pliku w selekcyjnym eksporcie nie jest dowodem braku dokumentu.

## 2. Konstytucja projektu

Odnaleziony plik Biblioteki: CONSTITUTION-v0.3.3--2025-04-30.md — 69 608 B.

Wewnętrzny nagłówek dokumentu: „Konstytucja Systemu · v0.2.5 · 2025-04-21”.

To rozbieżność nazwy pliku i wersji wewnętrznej. Dokument zawiera m.in.:
- hierarchię Człowiek → Relacja → Potrzeba → Środowisko;
- OmniKernel: Identity, Trust, Signal, State, Time;
- zasady decentralizacji i lokalności;
- RealBond, Trust Line DAG, Genesis i Proof of Meeting;
- rozdzielenie TrustMetric i TrustStatus;
- kręgi Dunbara 5/15/50;
- granicę autonomii systemu i człowieka;
- reguły implementacji, wersjonowania i ADR.

**Stan w repozytorium P2P main (sprawdzenie 21.12.2026):** constitution/README.md opisuje katalog i wskazuje, że PROJECT_CONSTITUTION.md oraz inne pliki są obszarami planowanymi, nie dowodem ich istnienia. W Bibliotece znajduje się jednak dokument Konstytucji opisany powyżej. To luka synchronizacji źródeł, nie dowód, że Konstytucja nie istnieje.

Nie kopiuję ani nie aktualizuję Konstytucji do repozytorium w ramach tej rekonstrukcji, ponieważ wymagałoby to decyzji o kanonicznej wersji, nazwie, wersjonowaniu i statusie.

## 3. Statut / Kodeks

W rozmowie z 08.12.2024 (6755b7a2-7580-8008-9bd0-6bde958b5565) występuje „Statut DAO Głównego” w ramach wczesnego modelu zarządzania lokalnymi grupami. W rozmowach z kwietnia 2026 pojawia się rozróżnienie „Kodeks systemu” jako reguły zachowania node'a i „Manifest” jako odpowiedź, dlaczego system istnieje.

W 105 rekordach metadanych Biblioteki nie zidentyfikowano odrębnego pliku zatytułowanego jako aktualny, zatwierdzony Statut/Kodeks projektu. To nie jest dowód nieistnienia dokumentu poza tym archiwum.

## 4. Manifest

**24.04.2025** (6809e42a-d480-8008-8a13-ed59bb878ae8) zawiera szkic „Manifestu Systemu P2P – Organizmu Autonomicznego”. Kolejne rozmowy rozwijają manifest i jego zakres, w tym 05.05.2026 i 07.06.2026 (6a254e4f-e368-83eb-a497-fe2b9b4e1cac).

Nie odnaleziono w 105 rekordach metadanych Biblioteki odrębnego pliku o jednoznacznej nazwie wskazującej na finalny, zatwierdzony Manifest P2P. Nie oznacza to, że dokument nie istnieje w repozytorium lub poza wyselekcjonowanym eksportem.

## 5. Konstytucja projektu a Engineering Constitution

To dwa różne dokumenty:
- **Project Constitution** określa sens, wartości, prawa, granice i niezmienniki P2P.
- **Engineering Constitution** określa proces inżynierski, role, dowody, granice autonomii AI i zasady zmian.

W repozytorium P2P znajduje się P2P_60-24_ENGINEERING_CONSTITUTION_v1.0.md. Nie zastępuje on Konstytucji projektu.

## 6. Rozbieżności wymagające decyzji człowieka

1. Który plik/wersja jest aktualną Konstytucją projektu: nazwa v0.3.3 czy wewnętrzny v0.2.5?
2. Gdzie znajdują się zatwierdzone wersje Statutu/Kodeksu i Manifestu poza selekcyjnym archiwum?
3. Czy dokumenty założycielskie mają zostać skopiowane do repozytorium P2P, a jeśli tak — w jakich ścieżkach i z jakim statusem?
4. Które fragmenty wczesnego DAO, RealBond-weksla, HPC/OFI, pożyczek i reputacji zostały później odrzucone lub ograniczone?

Do czasu rozstrzygnięcia nie wolno dopisywać tych dokumentów do repozytorium jako „approved” ani nadawać im nowej wersji.
