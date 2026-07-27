# Agent-01 sector codebook

Authoritative basis: `02_Enterprise_Architecture/EOM/source/PF-GLB-EA-EOM-0001.md`, Section 15, and the current asset-manifest `sector_scope` vocabulary.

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
| `WAT` | Water, wastewater, desalination and stormwater | Water security, desalination, treatment, reuse, networks, pumping and drainage assets. |
| `PWR` | Power, renewable energy, grid and storage | Generation, solar, battery storage, transmission, distribution, grid integration and controls. |
| `PML` | Ports, maritime, logistics and cold chain | Ports, terminals, marine works, logistics platforms, warehouses and temperature-controlled assets. |

## Classification rules

1. Every record must have one `primary_sector_code` from the table.
2. Cross-sector records must retain a primary code and list `affected_sector_codes` using pipe-separated codes, for example `DC|DCL`.
3. Use the most specific sector supported by the evidence. Do not classify an airport terminal as `INF` merely because it is infrastructure.
4. Do not invent new codes. WAT, PWR and PML were owner-approved on 24 July 2026; any further extension must be recorded for human review before use.
5. `DC` never means district cooling. Use `DCL`.
6. If photovoltaic direct-current capacity is discussed, write `GWdc` and state that it means photovoltaic direct-current nameplate capacity.
7. Sector classification does not imply an opportunity is qualified or commercially accessible.
