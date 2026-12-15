# Andres Gaona Website

This repository contains the Hugo source for Andres Gaona's robotics portfolio and blog.

## Main Folders

- `content/`: editable Hugo pages and posts.
- `assets/`: optimized images and videos used by the site.
- `layouts/`: site-owned Hugo templates for the shared shell, homepage, archives, and project pages.
- `project_sources/`: source notes and project writeups used to prepare portfolio posts.
- `scripts/`: local maintenance scripts, including media conversion tools.
- `themes/LoveIt/`: legacy vendored theme retained for reference; it is no longer loaded by Hugo.
- `public/`: generated Hugo output currently kept in the repository.

## Editing Workflow

Edit portfolio posts in `content/posts/` and the About page in `content/about/`.

Use `project_sources/` for source material, drafts, and richer project notes. Use `assets/` for the optimized media files referenced by Hugo content.

Media processing tools live in `scripts/process_images/`. The scripts use their own folder as the base path, so they can be run from the repository root or from inside `scripts/process_images/`.

## Project Ordering

The Projects page groups posts into the sections listed in `data/project_groups.toml`. Inside each section, posts are sorted by their front matter `weight`, from lowest to highest. A post missing from that file appears in a final "More projects" section.

The homepage carousel and project grid are set separately in `data/home_projects.toml`, which also holds the short summaries and labels both pages use.

Current weights:

| Weight | Post | Project |
|---:|---|---|
| 10 | `post_11` | One Motion API for EtherCAT Drives from Many Vendors |
| 20 | `post_09` | Teaching an In-House Quadruped Robot to Walk |
| 30 | `post_10` | Building a Panda Robot That Grips, Climbs, and Walks |
| 31 | `post_15` | Teaching the Panda Robot to Walk with Reinforcement Learning |
| 35 | `post_12` | Teaching a Panda Robot to Pick Up Bamboo with MoveIt 2 |
| 40 | `post_08` | Building Indoor Mobile Robots, From a Student Prototype to an Industrial AMR |
| 50 | `post_06` | A Robot That Sorts Plastic Waste on a Moving Conveyor |
| 60 | `post_05` | Teaching a Robot Where to Grab Objects It Has Never Seen |
| 70 | `post_04` | Teaching a SCARA to Follow What Its Camera Sees |
| 75 | `post_13` | Turning G-code into Motion on an EtherCAT Controller |
| 77 | `post_14` | Steering a Six-Legged Platform to Simulate Drone Motion |
| 80 | `post_03` | Letting a Swarm Tune the Machine |
| 90 | `post_01` | From Point Clouds to Automatic Robot Paths |
| 100 | `post_02` | Teaching a Robot Trajectory in Virtual Reality |
| 110 | `post_07` | Predicting Where a Satellite Will Be So an Antenna Can Follow It |

## Visualize Locally

From the repository root, run:

```sh
hugo server -D
```

Then open the local URL printed by Hugo, usually:

```text
http://localhost:1313/
```

If port `1313` is already in use, Hugo will print a different local address. Use the address it reports.

## Build

To generate the static site into `public/`, run:

```sh
hugo --minify
```

GitHub Pages is configured in `.github/workflows/hugo.yml` and builds the site on pushes to `main`.

## Public Folder Policy

`public/` is generated output, but it is currently present in this repository. If you keep this policy, rebuild with Hugo after content or asset changes so the generated site stays synchronized with the source.
