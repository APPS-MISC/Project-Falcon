# Project Falcon Command Centre — GitHub Pages migration

Source: user-supplied Project-Falcon-Portal-Review-v5 (2).zip.
Original page, styling, backbone data and interaction code retained. ChatGPT-specific
hosting, database/auth examples and build tooling excluded. The original npm lockfile
is retained; the build uses standard Next.js static export. The root landing page
in the Git repository is not overwritten: GitHub Pages serves the generated export instead.

## Install into the existing repository

1. Extract the contents of this ZIP into the root of the local APPS-MISC/Project-Falcon
   repository (merge directories; do not create an additional enclosing folder).
2. In that repository, inspect the changes then run:
   ```
   git add website .github/workflows/falcon-command-centre-pages.yml FALCON-WEBSITE-DEPLOYMENT.md
   git commit -m "Migrate original Falcon V5 Command Centre to GitHub Pages"
   git push origin main
   ```
3. Go to https://github.com/APPS-MISC/Project-Falcon/settings/pages and set
   Build and deployment > Source to GitHub Actions (not Deploy from a branch).
4. Go to https://github.com/APPS-MISC/Project-Falcon/actions and run
   Deploy Project Falcon Command Centre if needed.
5. Confirm successful build and deployment, then open:
   https://apps-misc.github.io/Project-Falcon/

The workflow copies the repository's current PDF and HTML publication folders into
the static artifact. PDF previews use same-origin URLs. It does not refresh the
historical V5 programme snapshot or document catalogue automatically.

Verification: source inspection and ZIP integrity only. npm build and browser
interaction testing require a working npm registry connection and are not
confirmed in this environment. The site is not yet deployed.
