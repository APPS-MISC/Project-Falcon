# PF-UAE-MKT-INV-0001 repository handoff

Extract this ZIP into the root of the local Project Falcon repository. The numbered folders are aligned to the repository structure.

Recommended local workflow:

```powershell
git fetch origin
git switch -c deliverable/PF-UAE-MKT-INV-0001 origin/main
git add 03_UAE 11_Data 13_Publications 14_Miscellaneous_Data README_GIT_HANDOFF.md
git status --short
git lfs status
git commit -m "feat(uae): add infrastructure investment pipeline baseline"
git push -u origin deliverable/PF-UAE-MKT-INV-0001
```

Git LFS should capture DOCX, PDF and XLSX files. Review `git lfs status` before pushing. Create a pull request to `main`, review and merge it, then update the local `main` branch.
