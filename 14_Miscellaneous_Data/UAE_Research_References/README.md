# Project Falcon — Simplified UAE Research References

This folder is intentionally flat. It is the controlled contents of the programme's `14_miscellaneous_data` source folder. Copy the entire `UAE_Research_References` folder into:

```text
14_Miscellaneous_Data\UAE_Research_References
```

## What is included

- 64 unique source records consolidated from:
  - PF-UAE-MKT-OVR-0001
  - PF-UAE-MKT-ECO-0001
  - PF-UAE-MKT-CON-0001
  - PF-UAE-MKT-DEM-0001
- One `.url` shortcut for every source.
- One YAML metadata file for every source.
- One Markdown evidence/snippet card for every source.
- Original public PDFs where a stable direct download was available.
- Selected evidence-page PNGs from archived PDFs.
- Derived figures used in the four controlled reports.
- CSV and Excel master source catalogues.
- A report-to-source usage map.
- A duplicate-resolution log.
- A package checksum inventory.

## Current package control

- Package ID: `PF-GLB-DAT-SRC-0001`
- Issue: `Issue 0.2`
- Updated: `2026-07-18`
- Unique sources: `64`
- Report–source links: `72`
- Duplicate groups resolved: `7`
- Derived figures: `30`
- Latest deliverable incorporated: `PF-UAE-MKT-DEM-0001`

## Simple operating rule

Before an agent adds a source:

1. Search `MASTER_SOURCE_MANIFEST.csv` using the normalised URL, title and publisher.
2. Reuse the existing `source_id` when the publication is unchanged.
3. Create a new source record only for a genuinely new publication or a materially different version.
4. Add the new report relationship to `SOURCE_USAGE_MAP.csv`.
5. Do not overwrite an archived original PDF.
6. Treat `.url` files and snippets as navigation aids; the original publication remains authoritative.

## Copyright and access

Full webpage copies are not included. Dynamic webpages are represented by a link, metadata and a Project Falcon evidence card. Licensed sources, including MEED, are link-only. Original PDFs are included only where a stable public download was available.
