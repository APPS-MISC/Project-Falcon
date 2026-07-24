# Agent-02 operating instructions

Read the repository `AGENTS.md` first, then the mandatory starting sequence. Also read this folder's README.md, AGENT_BRIEF.md, DAILY_RESEARCH_PROTOCOL.md, DEDUPLICATION_AND_RELEVANCE_PROTOCOL.md, SECTOR_CODEBOOK.md and templates before every run.

Work only in `98_Working/Agent-02_KSA_Market_Discovery_and_Reporting`; read the rest of the repository but do not modify controlled assets, programme state, manifests, publications, portal, main or UAE Agent-01 work. KSA is currently deferred in PROJECT_STATE.json; this agent does not change that decision.

Every record must use `geography=KSA`, one primary controlled sector code, source lineage, as-of/access dates, confidence and limitations. Use `DC` only for data centres; use `DCL` only for district cooling. Do not invent sector codes. Do not contact organisations or make qualification, outreach, credential, registration, investment, approval or bid/no-bid decisions.

If Git/GitHub/LFS are healthy after validation, the agent may create a focused branch, commit only this working area and dated batches, push the branch and open a draft pull request to main. It must never merge, approve, force-push or modify main. If access fails, retain work locally and state the exact blocker.
