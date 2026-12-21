# 09 — Słownik warstw koncepcyjnych: SFO, Kernel-DNA, SEE, TAL, AIRN

**Źródło główne:** P2P_60-24_OneClick_Evo_Positiv_START_2026-08-12.md oraz powiązane artefakty Graph Engineering z 26.08.2026.  
**Status:** słownik rekonstrukcyjny. Definicje opisują kierunek z dokumentu START, nie potwierdzają implementacji.

## 1. Trzy różne znaczenia słowa „kernel”

| Nazwa | Pytanie, na które odpowiada | Zakres |
|---|---|---|
| OmniKernel | Jakie prawa/pojęcia muszą istnieć w każdym systemie? | fundament ontologiczny: Identity, Trust, Signal, State, Time |
| Kernel-DNA | Co runtime powinien gwarantować? | kontrakty wykonawcze, np. encje, stany, zdarzenia, relacje, reguły, dystrybucja |
| Microkernel v0.1 | Jaki jest najmniejszy mechanizm, który umożliwia współpracę modułów? | proponowany Event Bus + Registry |

Nie są to synonimy. OmniKernel jest modelem praw/pojęć, Kernel-DNA opisuje zobowiązania runtime, a Microkernel jest minimalnym mechanizmem wykonawczym. Dokumenty z różnych dat używają słowa „kernel” w różnych zakresach; przy każdej specyfikacji trzeba podać, o który poziom chodzi.

## 2. SFO — System Foundation Ontology

SFO opisuje, **co istnieje w świecie systemu**: byty, stany, relacje, zdarzenia, ograniczenia i dowody.

W dokumencie START 2026-08-12 pojawia się zestaw:

- A — Agent
- S — State
- R — Relation
- E — Event
- O — Constraint
- Σ — Attractor
- Evidence — materiał obserwacyjny/dowodowy wspierający lub podważający twierdzenie

SFO odpowiada na pytanie „co istnieje?”, a nie „jak to uruchomić?”. Wymaga późniejszego, wersjonowanego słownika i formalnego mapowania na ontologię P2P.

## 3. Kernel-DNA v3.x

Dokument START przedstawia Kernel-DNA jako specyfikację Runtime Contracts — opisuje, **co runtime MUST zapewnić**, bez narzucania jednej implementacji.

Wskazane obszary kontraktów:
1. Entity Management — tworzenie, usuwanie i odczyt encji.
2. State Transitions — zmiany stanu i historia.
3. Event History — logowanie, zapytania i odtwarzanie zdarzeń.
4. Relations — tworzenie, usuwanie i wyszukiwanie relacji.
5. Rules Enforcement — stosowanie i walidacja reguł.
6. Distribution — operacje sieciowe P2P.

Późniejsza redukcja Microkernel nie oznacza automatycznie usunięcia tych potrzeb. W tym modelu kontrakty mogą być realizowane przez moduły nad minimalnym kernelem. Dokładne mapowanie i status każdego kontraktu wymagają zatwierdzonej specyfikacji.

## 4. SEE — Structural Evolution Engine

SEE jest opisany jako silnik modelowania i ewolucji reprezentacji rzeczywistości. Nie jest zwykłą bazą danych.

Wskazane warstwy:
- **MRL — Model Reality Layer:** modelowana reprezentacja rzeczywistości.
- **LCL — Local Control Layer:** lokalna kontrola i interpretacja.

SEE może reprezentować agentów, stany, relacje, zdarzenia, ograniczenia, Evidence, atraktory i ich zmiany w czasie. W tym modelu system utrzymuje model rzeczywistości, ale nie utożsamia modelu z prawdą.

## 5. I5 — Continuous Learning

I5 opisuje zasadę, że każdy model pozostaje prowizoryczny, dopóki kolejne dowody nie potwierdzą jego użyteczności.

Pętla uczenia z dokumentu START:

~~~text
Operation → Impact → Evidence → Confidence
→ Knowledge → Better Decision
~~~

Model nie jest prawdą dlatego, że istnieje. Powinien być weryfikowany przez obserwacje, wyniki i nowe dowody. To kierunek epistemiczny i projektowy; nie oznacza, że mechanizm uczenia jest już częścią runtime P2P.

## 6. TAL — Translator of Reality

TAL ma izolować ontologię systemu od szczegółów świata zewnętrznego.

~~~text
REAL WORLD → TAL → MODEL / SEE → KERNEL / AGENTS
~~~

TAL jest granicą translacji: API, urządzenia, formaty, usługi i inne systemy zewnętrzne nie powinny definiować ontologii całego P2P. Szczegóły kontraktu TAL pozostają do formalizacji.

## 7. AIRN — AI Resource Network

AIRN jest koncepcją rozproszonej sieci zasobów AI. W dokumencie START wymieniono m.in. compute, CPU, GPU, RAM, storage, bandwidth i specjalistyczne Capability.

Cel: system nie jest związany z jednym modelem AI ani jednym komputerem. Zasoby mogą być odkrywane i dobierane według potrzeb oraz możliwości węzłów. AIRN pozostaje koncepcją architektoniczną, nie potwierdzonym produkcyjnym zasobnikiem AI.

## 8. Capability Network i Semantic Router

Capability to zdolność wykonania określonej operacji, którą może udostępniać węzeł lub moduł.

Przepływ Semantic Router w dokumencie START:

~~~text
USER INTENT / NEED
    ↓
SEMANTIC INTERPRETATION
    ↓
CAPABILITY DISCOVERY
    ↓
NODE SELECTION
    ↓
EXECUTION
    ↓
RESULT
~~~

OneClick polega na tym, że użytkownik wyraża intencję, a system dobiera dostępne możliwości. Nie oznacza to pominięcia zgody, autoryzacji, zaufania ani kontroli człowieka.

## 9. Event Bus i Gossip

Event-first oznacza, że komponenty komunikują się przez zdarzenia i subskrypcje, a nie przez sztywne zależności między wszystkimi modułami. Gossip jest jednym z rozważanych mechanizmów propagacji informacji w sieci rozproszonej.

W Microkernel v0.1 Event Bus jest częścią minimalnego jądra. Gossip, transport i dystrybucja mogą być osobnymi modułami/adapterami. Nie należy utożsamiać Event Bus z kompletnym protokołem sieciowym.

## 10. ACCE i OMF

- **ACCE — P2P_ACCE_Consensus_Communication_Engine.md (02.06.2026):** odnaleziony artefakt poświęcony silnikowi komunikacji i konsensusu. Jego pełna rola i relacja do późniejszego Event Bus wymagają osobnego odczytu i mapowania.
- **OMF — Omni-Ontology Framework:** nazwa widoczna w dashboardzie dodanym 21.12.2026; dashboard prezentuje 10 atomów, 22 typy relacji i 4 stany. Ponieważ jest to statyczny prototyp UI, wartości te są przykładową reprezentacją i nie są tu uznawane za kanoniczną ontologię.

## 11. Statusy pojęć

| Pojęcie | Status na podstawie odnalezionych źródeł |
|---|---|
| SFO | koncepcja i materiały ontologiczne; wymaga formalnego zamrożenia |
| Kernel-DNA v3.x | kierunek/specyfikacja kontraktów w START; wymaga pełnego crosswalk |
| Microkernel v0.1 | minimalna propozycja EventBus + Registry; kod nie został potwierdzony |
| SEE | kierunek modelowania i ewolucji reprezentacji |
| I5 | zasada uczenia opartego na dowodach |
| TAL | koncepcja granicy translacji świata zewnętrznego |
| AIRN | koncepcja rozproszonej sieci zasobów AI |
| Capability Network | kierunek odkrywania i używania zdolności |
| Semantic Router | koncepcja przepływu od intencji do wykonania |
| ACCE | artefakt źródłowy istnieje; rola wymaga dalszej analizy |
| OMF | widok w prototypie HTML; nie uznany za kanoniczny |

## 12. Ważna rozbieżność języka i runtime

Dokument START z 12.08.2026 wskazuje Go jako wybrany język MVP i opisuje rozbudowany system poznawczy. Późniejsze repozytorium P2P ma runtime Python/TCP. To historyczna zmiana kierunku/implementacji, a nie powód do przepisywania obecnego kodu na Go.

Najpierw należy ustalić kontrakt i granicę komponentu. Dopiero potem decydować, czy istniejący runtime ma zostać rozszerzony, zastąpiony czy pozostać niezależną implementacją.
