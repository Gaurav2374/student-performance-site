# Deploy Student Performance Site

This project is a static site and can be deployed with GitHub Pages.

## 1) Initialize Git (first time only)

Run in PowerShell:

```powershell
cd "C:\Users\Pravi\student-performance-site"
git init
git branch -M main
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

## 2) Enable GitHub Pages

In your GitHub repository:

1. Open **Settings** → **Pages**.
2. Set **Source** to **GitHub Actions**.

The workflow file at `.github/workflows/deploy.yml` will publish the site automatically on each push to `main`.

## 3) Open your live site

Your site URL will be:

`https://<your-username>.github.io/<your-repo>/`

## Local preview (optional)

```powershell
cd "C:\Users\Pravi\student-performance-site"
python -m http.server 5500
```

Then open `http://localhost:5500`.
