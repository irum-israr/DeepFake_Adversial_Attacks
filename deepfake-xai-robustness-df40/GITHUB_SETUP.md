# Put this prepared project on GitHub

The GitHub repository itself **has not been created or published**. This ZIP contains the full ready-to-upload repository folder.

**Suggested repository name:** `deepfake-xai-robustness-df40`

## No-terminal option (browser)

1. Open https://github.com/new and create a **Public** or **Private** repository with the suggested name. For a public academic portfolio, choose Public only if your teammates agree.
2. Download and extract the ZIP supplied with this project.
3. In the newly created GitHub repository, choose **Add file → Upload files**. Drag the **contents** of the extracted `deepfake-xai-robustness-df40/` folder so that `README.md` is at the repository root.
4. Commit the upload to `main`.
5. Open the main repository page. The README should show the methodology figure and the tables; `workflow/methodology.mmd` contains the editable diagram.

Reference: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository

## Git / terminal option

After you create an *empty* GitHub repository, open a terminal **inside the extracted folder**:

```bash
git init
git add .
git commit -m "Publish audited DF40 GenD and CLIP results"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/deepfake-xai-robustness-df40.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username. These commands need Git installed and GitHub authentication.

## Verify before publishing

```bash
python scripts/verify_outputs.py
```

Keep data subject permissions and team approval in mind before switching a repository to Public. This repo intentionally omits raw face datasets and model weights. The prior manuscript PDF with reported figure-label overlaps is **not bundled**; only the curated experimental outputs and diagrams are included.
