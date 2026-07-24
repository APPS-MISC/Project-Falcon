# Agent-02 sector codebook

Authoritative basis: `02_Enterprise_Architecture/EOM/source/PF-GLB-EA-EOM-0001.md`, Section 15. Agent-02 uses the same controlled sector ontology as Agent-01; geography is KSA.

| Code | Controlled sector | Working scope |
|---|---|---|
| `DC` | Data centres and mission-critical facilities | Hyperscale, colocation, enterprise and AI infrastructure; mission-critical engineering, cooling, power, controls, resilience, commissioning and operations. |
| `DCL` | District cooling and central energy plants | District energy networks; central cooling and energy plants; thermal storage; plant optimisation; utility interfaces and operations. |
| `AP` | Airports | Airside and landside assets, terminals, cargo, aviation-support infrastructure and airport operating systems. |
| `RLT` | Metro and rail | Metro, passenger rail, freight rail, stations, depots, tunnels and rail operating infrastructure. |
| `HC` | Healthcare | Hospitals, clinics, laboratories and other clinical or high-reliability health facilities. |
| `CMR` | Commercial, mixed-use and hospitality | Offices, retail, mixed-use developments, hotels, resorts and associated precinct assets. |
| `INF` | Infrastructure and government facilities | Public infrastructure and government/civic facilities that do not belong more specifically to another controlled sector. |
| `IND` | Industrial facilities | Manufacturing, process, logistics-support and other industrial facilities not more specifically classified elsewhere. |

## Classification rules

1. Every record has one `primary_sector_code` from this table and `geography=KSA`.
2. Cross-sector records retain a primary code and list `affected_sector_codes` as pipe-separated codes, e.g. `DC|DCL`.
3. Use the most specific sector supported by evidence; do not classify an airport terminal as `INF` merely because it is infrastructure.
4. Do not invent new codes. Record ambiguity or proposed extensions in the batch handoff for human review.
5. `DC` never means district cooling. Use `DCL`.
6. If photovoltaic direct-current capacity is discussed, write `GWdc` and define it as photovoltaic direct-current nameplate capacity.
7. Sector classification does not imply opportunity qualification or commercial accessibility.
