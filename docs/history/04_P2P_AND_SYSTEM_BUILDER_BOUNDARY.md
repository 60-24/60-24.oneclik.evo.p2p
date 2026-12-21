# 04 — P2P 60-24 i System Builder: wspólny kierunek, odrębne systemy

**Status:** opis granicy architektonicznej i historycznego powiązania.

## 1. Najważniejsze rozróżnienie

**P2P 60-24 OneClick Evo i System Builder są dwoma odrębnymi projektami.** Łączy je kierunek myślenia i zasady, ale nie należy ich scalać w jeden runtime, jedno repozytorium ani jedną ontologię bez jawnego kontraktu.

- **P2P 60-24** — konkretny system/ekosystem docelowy: węzły, komunikacja, tożsamość, relacje, zaufanie, zdarzenia, dowody i możliwości współpracy.
- **System Builder** — osobny system i metoda budowania, składania, testowania, weryfikowania i rozwijania systemów oraz modułów.

## 2. Genealogia pomysłu

Wcześniejszy projekt zakładał rozbudowany system z wieloma funkcjami i modułami. Doświadczenie złożoności doprowadziło do minimalizacji fundamentu: zamiast instalować wszystkie domeny w każdym węźle, P2P ma mieć małe, stabilne jądro, a specjalistyczne możliwości powinny być dołączane wtedy, gdy są potrzebne.

Z tego kierunku wyłoniła się potrzeba odrębnego Buildera: wyspecjalizowany użytkownik lub zespół może tworzyć, składać, sprawdzać i rozwijać systemy/moduły bez rozdymania podstawowego runtime P2P.

Historyczny dokument SYSTEM_BUILDER.md z 04.09.2026 mówi, że P2P 60-24 jest pierwszym systemem docelowym, który ma zostać zbudowany z użyciem rozwijanego Buildera. Późniejsze ustalenia utrwalają osobne repozytoria i osobne obszary wiedzy.

## 3. Dwa poziomy odpowiedzialności

| Pytanie | P2P 60-24 | System Builder |
|---|---|---|
| Co jest budowane? | konkretny zdecentralizowany ekosystem P2P | systemy, moduły i artefakty |
| Główna odpowiedzialność | działanie węzłów i relacji w sieci | proces budowy, weryfikacji i ewolucji |
| Główne byty | człowiek, node, identity, relation, event, evidence, trust, capability | intent, spec, ontology, graph, contract, module, test, artifact, evidence |
| Runtime | runtime węzła P2P | środowisko/agentowy proces budowy i kontroli |
| Główne ryzyko pomylenia | utożsamienie połączenia z relacją lub identity z trust | utożsamienie Buildera z runtime P2P |
| Repozytorium | 60-24/60-24.oneclik.evo.p2p | 60-24/60-24-system-builder |

## 4. Wspólny model pracy

Projekty mogą dzielić zasady ogólne:
- człowiek definiuje intencję i zatwierdza decyzje fundamentalne;
- ontologia poprzedza architekturę;
- architektura jest wyrażana przez kontrakty;
- implementacja musi mieć testy i dowody;
- historia decyzji jest zachowywana;
- AI pracuje w określonych granicach autonomii;
- małe kontrakty i małe kroki ograniczają ryzyko.

Wspólne zasady nie oznaczają wspólnych dokumentów normatywnych. Każdy projekt powinien mieć własną Konstytucję/Engineering Constitution, ontologię, rejestr decyzji, testy i dowody.

## 5. Kanoniczny łańcuch Buildera — jako model procesu

Dokument SYSTEM_BUILDER.md opisuje pipeline:

~~~text
HUMAN INTENT
    ↓
CONSTITUTION
    ↓
ONTOLOGY
    ↓
GRAPH
    ↓
ARCHITECTURE
    ↓
CONTRACTS
    ↓
MODULES / SERVICES
    ↓
TESTS
    ↓
IMPLEMENTATION
    ↓
RUNTIME
    ↓
OBSERVATION
    ↓
EVIDENCE
    ↓
VALIDATION
    ↓
LEARNING
    ↓
CONTROLLED EVOLUTION
~~~

To model procesu Buildera, a nie obowiązkowy wewnętrzny stos P2P.

## 6. Granica integracji

Builder może wytwarzać lub weryfikować moduły, kontrakty, testy, artefakty i aktualizacje przeznaczone dla P2P. P2P nie powinno wymagać uruchomienia Buildera do codziennego działania węzła. Builder nie powinien przejmować tożsamości, stanu ani zaufania użytkownika P2P.

Integracja wymaga jawnego kontraktu: format artefaktu, manifest, podpis, uprawnienia, wersjonowanie, kompatybilność, sandbox, testy i procedura aktualizacji.

## 7. Stan repozytoryjny

Repozytoria są odrębne:
- P2P: 60-24/60-24.oneclik.evo.p2p;
- Builder: 60-24/60-24-system-builder.

W dokumentach z grudnia 2026 występują osobne handoffy i osobne PR. Nie należy łączyć ich PR-ów ani przenosić zasad P2P do Buildera bez jawnej decyzji.

## 8. Zasada końcowa

**P2P jest systemem, który ma działać dla ludzi. System Builder jest narzędziem do budowania i kontrolowanej ewolucji systemów. Łączy je metoda, nie tożsamość.**
