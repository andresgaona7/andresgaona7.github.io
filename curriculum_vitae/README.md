# Andres Gaona CV

Maintainable LaTeX source for a two-page, ATS-friendly Robotics R&D CV.

## Structure

- `main.tex`: CV entrypoint.
- `cvstyle.tex`: shared layout, typography, section, and list styles.
- `sections/`: editable content files included by `main.tex`.

## CV Sections

The CV is composed from these section files:

- `sections/profile.tex`: professional summary.
- `sections/skills.tex`: technical skills grouped for robotics engineering roles.
- `sections/experience.tex`: work experience.
- `sections/projects.tex`: selected robotics and automation projects.
- `sections/education.tex`: education, thesis work, and awards.
- `sections/languages.tex`: language proficiency.

## Build

Install a local TeX distribution first. TinyTeX is the recommended lightweight option.

Build `main.tex` from this directory:

```sh
cd /Users/andresgaona/Documents/my_website/curriculum_vitae
latexmk -xelatex main.tex
```

The expected output is `build/main.pdf`. After a successful build, `.latexmkrc`
also copies it to `../static/andres-gaona-cv.pdf`, the file the website serves.
Commit that PDF together with the source changes.

If TinyTeX was installed but `latexmk` is not on PATH yet, use:

```sh
export PATH="$PATH:/Users/andresgaona/Library/TinyTeX/bin/universal-darwin"
latexmk -xelatex main.tex
```

This project writes build output to `build/`.

## Notes

- Build settings are defined in `.latexmkrc`.
- `build/` is ignored by the website repo's `.gitignore`.
- Keep project names the same as the website's post titles, and claims within
  what the posts say.
- Edit section files instead of putting content directly into `main.tex`.
