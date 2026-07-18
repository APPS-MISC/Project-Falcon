# Commit instructions

```bash
git status --short
git add -- 03_UAE/01_Country_Intelligence/Demographics_and_Workforce_Context 11_Data/Asset_Catalogue 13_Publications/DOCX 13_Publications/PDF 14_Miscellaneous_Data/UAE_Research_References
git diff --cached --stat
git commit -m "Add UAE demographics and workforce intelligence asset"
git push -u origin "$(git branch --show-current)"
```
