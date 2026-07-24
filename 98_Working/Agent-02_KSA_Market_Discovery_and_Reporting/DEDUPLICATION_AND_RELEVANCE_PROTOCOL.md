# Agent-02 deduplication and relevance protocol

Before every batch, recursively inspect all prior KSA daily batches and build indexes of normalized URLs, source IDs, publishers, titles, dates, source families, entities, projects, claims, opportunities, conflicts, gaps and stale review triggers.

Classify every candidate as `new`, `updated`, `corroborating`, `conflict`, `gap_followup`, `duplicate` or `irrelevant`. Retain only the first five in the evidence pack. Record aggregate counts of all categories in the handoff. Do not write unchanged duplicate sources, claims, opportunities, sector notes or search-result dumps.

Normalize URLs by removing tracking parameters/fragments/trailing slashes where safe. Compare publisher, title, date, source family and content. Reuse an existing source or record ID when evidence is unchanged. Create a new record only for a material revision, new corroboration, conflict or gap resolution.

Match opportunities on normalized project/entity, asset type, location, owner/sponsor and procurement/package identity. Update existing records rather than create repeats. Do not infer procurement, award, access, capacity, value or revenue. Reject material outside KSA, outside approved sectors, undated/unverifiable promotion, generic global commentary without KSA implication, unsupported market-size claims and any content that adds no decision value.
