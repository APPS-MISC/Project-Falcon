# Weekly Reporting Agent Instructions

## Retrieval sequence

1. Load `MASTER_SOURCE_MANIFEST.csv`.
2. Filter for the relevant country, domain, publisher, source family and `used_by_assets`.
3. Check `publication_date`, `captured_at`, `status`, `confidence` and `review_trigger`.
4. Use `normalised_url` to test for duplication.
5. Prefer archived original PDFs where `snapshot_status` indicates an archived document.
6. Use the `.url` shortcut to verify dynamic webpages before publication.
7. Reuse an existing source ID when the source has not materially changed.
8. Where a recurring publication has a newer issue, create a new source record in the same `source_family_id`.
9. Record the new report relationship in `SOURCE_USAGE_MAP.csv`.
10. Never treat a Project Falcon snippet as the authoritative original source.
11. For every new deliverable, update the package metadata, master manifest, usage map, duplicate log, derived-figure index and checksum inventory before issue.

## Minimum evidence controls

- Identify the publication date and the period the data applies to.
- Preserve different forecasts separately.
- Mark provisional, licensed, translated or title-only sources explicitly.
- Do not infer project addressability from headline pipeline values.
- Retain the original source ID in all generated weekly-report evidence records.
