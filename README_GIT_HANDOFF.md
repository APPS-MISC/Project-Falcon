# PF-UAE-MKT-GOV-0001 repository handoff

Extract this ZIP into the root of the local Project Falcon repository. The numbered folders are already aligned to the repository structure.

Recommended local workflow:

```powershell
git fetch origin
git switch -c deliverable/PF-UAE-MKT-GOV-0001 origin/main
git add 03_UAE 11_Data 13_Publications 14_Miscellaneous_Data README_GIT_HANDOFF.md
git status --short
git lfs status
git commit -m "feat(uae): add government and institutional structure baseline"
git push -u origin deliverable/PF-UAE-MKT-GOV-0001
```

Git LFS should capture the DOCX, PDF and XLSX files under the repository's existing `.gitattributes` rules. Review `git lfs status` before pushing.
