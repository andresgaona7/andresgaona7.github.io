# Portfolio TODO: tasks for separate agents

Each task below is meant to be run by **one agent in its own chat**. Start a
chat, tell the agent: *"Read `plans/TODO.md` and do task T<n>."* The agent
should read the **Rules for every agent** section first, then only its own task.

When a task is done, the agent ticks its box in the table below and adds a
one-line note under its task's **Result** heading.

| Status | Task | Depends on |
| --- | --- | --- |
| [x] | [T1. Check the public `mccl` repo on GitHub](#t1-check-the-public-mccl-repo-on-github) | — |
| [x] | [T2. Update the CV to match the website](#t2-update-the-cv-to-match-the-website) | — |
| [x] | [T3. New C++ sample: CiA 402 drive state machine](#t3-new-c-sample-cia-402-drive-state-machine) | — |
| [x] | [T4. Publish the G-code interpreter](#t4-publish-the-g-code-interpreter-post_13) | — |
| [x] | [T5. Publish the PSO auto-tuner](#t5-publish-the-pso-auto-tuner-post_03) | — |
| [x] | [T6. Publish the point-cloud slicer](#t6-publish-the-point-cloud-slicer-post_01) | — |
| [x] | [T7. Publish the waste-sorter vision module](#t7-publish-the-waste-sorter-vision-module-post_06) | — |
| [x] | [T8. Publish the satellite tracker](#t8-publish-the-satellite-tracker-post_07) | — |
| [x] | [T9. Draft the GitHub profile cleanup](#t9-draft-the-github-profile-cleanup) | T1 |
| [x] | [T10. Link the code and the CV from the website](#t10-link-the-code-and-the-cv-from-the-website) | T2, and any of T3–T8 and T11–T14 that are published |
| [x] | [T11. New sample: Stewart platform control](#t11-new-sample-stewart-platform-control-post_14) | — |
| [x] | [T12. Panda RL walking policy](#t12-panda-rl-walking-policy-post_15) | — |
| [x] | [T13. Panda MoveIt 2 grasp pipeline](#t13-panda-moveit-2-grasp-pipeline-post_12) | — |
| [x] | [T14. Panda balance-aware gait](#t14-panda-balance-aware-gait-post_10) | — |

T1 should run first: if the public `mccl` repo contains MCCL code, it has to be
dealt with before anything else is published.

---

## Rules for every agent

### Ask, don't guess

- **When anything is unclear, missing, or conflicting, stop and ask the user**
  (use the AskUserQuestion tool if you have it, otherwise ask plainly in chat).
  Ask one short question at a time. Do not invent facts, numbers, dates,
  team sizes, or responsibilities to fill a gap.
- Ask before any step that is hard to undo or leaves this machine: pushing to
  GitHub, creating a repo, deleting files, overwriting the CV on the website,
  committing to the website repo.
- If you are unsure whether a piece of code was written by the user or by a
  colleague, ask. Only the user's own work may be published.

### Never publish these

These are the property of the user's employer (ITRI) or of third parties. They
must not appear in any public repo, in any form: not as source, not as
headers, not as binaries, not as copied snippets, not paraphrased line by line.

- **MCCL** (the department's motion-control library), its headers, DLLs,
  function names used as an API surface (`MCC_*` and similar), and its docs.
- **The Preset Tool** (ESI-to-ENI configuration tool) and **EcDriver**, in any
  version.
- **EC-Master** (commercial EtherCAT master), **RTX64**, and any other vendor
  SDK, driver, or licensed library. Do not commit their binaries or headers.
- ITRI names, logos, internal project names, customer or partner names,
  plant names, IP addresses, hostnames, file paths containing user names,
  serial numbers, license keys, credentials, and internal documents
  (`.pptx`, `.pdf` reports) from `info/`.
- Data or images recorded at customer sites (for example the recycling plant)
  and model weights trained on that data, unless the user confirms in chat
  that they may be published.

Where the published code needs one of these to run, **replace it with a small
interface and a simulated implementation** (for example `IMotionController`
with a `SimulatedMotionController`) so the code still builds, runs and can be
tested without the hardware.

### Ask about the right to publish

The code in `info/` was written at work. **Before preparing any repo from
`info/`, ask the user to confirm they have permission to publish that
project's code.** If they don't, stop and suggest a from-scratch
reimplementation instead (like T3).

### Where to work

- `info/` and `project_sources/` are git-ignored source archives. **Read them;
  never edit them.**
- **All code meant for GitHub goes in a new folder:
  `~/Documents/portfolio_code/`**, with **one new subfolder per repo**:
  `~/Documents/portfolio_code/<repo-name>/`. This applies to every code task
  (T3–T8).
  - Create the subfolder yourself, empty, and copy only the selected files into
    it. Never prepare code inside `info/`, `project_sources/`, the website repo,
    or a copy of an existing project folder.
  - If the subfolder already exists, stop and ask the user before touching it:
    another agent may be using it.
  - Start each repo with a fresh `git init`. **Never copy a `.git` folder,
    `bin/`, `obj/`, `build/`, logs, or `.DS_Store` from `info/`.**
  - Confirm the repo name with the user before creating its subfolder.
- The GitHub account is `andresgaona7`. The `gh` CLI is **not installed** on
  this machine. Do not install tools or push without asking; the default is
  that the user creates the GitHub repo and pushes, and you give them the
  exact commands.

### How to prepare a repo for publishing

Follow these steps for every code task (T4–T8), and the relevant ones for T3:

1. **Inventory.** List the source folders for the project in `info/post_xx/`,
   what each one does, the language and build system, and which parts the
   user wrote. Show this list to the user and ask which parts to publish.
2. **Select.** Copy only the chosen source files into the new repo folder.
   Leave out third-party code that has its own repo (link to it instead), and
   large media.
3. **Strip and replace.** Remove everything in *Never publish these*. Put a
   clean interface where the hardware or proprietary library was, plus a
   simulated implementation.
4. **Make it run.** It must build and run on a normal machine (macOS or
   Linux; for C# use .NET 8 SDK-style projects if the original targets old
   .NET Framework or WPF, and ask before porting a UI). Add a short example
   that shows the core idea working.
5. **Test.** Add a few focused automated tests of the core logic (parser,
   geometry, optimizer, state machine...).
6. **Scan.** Search the whole repo, including file names and comments, for:
   `MCCL`, `MCC_`, `Preset`, `EcDriver`, `EC-Master`, `RTX`, `ITRI`, `工研院`,
   customer or plant names, IP addresses, `C:\Users`, `/Users/`, e-mail
   addresses, passwords, tokens and keys. Show the user the search commands
   and the results.
7. **README.** Write a `README.md` in plain English: what the project is, what
   the code shows, how to build, run and test it, what was removed or
   simulated and why (one neutral sentence, no employer name needed), and a
   link to the matching portfolio post (see the table in T10).
8. **License.** Ask the user which license to use (suggest MIT).
9. **Hand over.** Commit locally, then give the user a short report: repo
   path, what's in it, what was removed, scan results, and the commands to
   create the GitHub repo and push. **Do not push yourself unless the user
   says so in chat.**

### Facts and style

- The website is the source of truth for project facts: each post's front
  matter (`facts:`), its "My contribution" section, and its "Engineering
  notes". Do not claim more in a README or the CV than the post supports.
- Edits to project posts must follow the project skill in
  `.claude/skills/portfolio-post-editor/SKILL.md`.
- Do not commit to the website repo without asking. Never commit anything
  from `info/` or `project_sources/`.

---

## T1. Check the public `mccl` repo on GitHub

**Why:** `github.com/andresgaona7/mccl` is a **public** repository. MCCL is the
employer's library and must not be published. This needs checking before any
other publishing work.

**Steps**

1. Look at the repo read-only, in the browser or with `git clone` into a
   scratch folder outside the website repo. Do not change anything on GitHub.
2. Report to the user what it contains: is it MCCL source, headers, binaries,
   or only the user's own code that uses MCCL? Also check its commit history,
   since deleted files remain visible there.
3. If it contains anything from *Never publish these*, tell the user plainly
   and give the options: make it private, or delete it. The user does this
   on GitHub themselves. Mention that a deleted repo may already have been
   cloned or cached.
4. Also note any other public repos that look like work code.

**Done when:** the user has your report and has decided what to do.

**Result:**
2026-12-15: `mccl` had only two placeholder text files and a link to the private `Preset-Tool` repo, with no MCCL code in its history. The user deleted `mccl`, `Preset-Tool` and `DatabaseTester` (old build files showed a `C:\Users\...ITRI` path). `lcm_sample` (`icl_integration`, possibly work code) is no longer public either; checked 2026-12-15, all four return 404.

---

## T2. Update the CV to match the website

**Where:** `curriculum_vitae/` (LaTeX). Edit the files in `sections/` and the
header in `main.tex`; don't put content directly in `main.tex`.
The PDF the website serves is `static/andres-gaona-cv.pdf`.

**Goal:** a two-page CV that says the same thing as the website, with links
from the CV to the website so a reader can check each claim.

**Source of truth:** `content/about/index.md`, and for each project the
`facts:` front matter, "My contribution" and "Engineering notes" in
`content/posts/post_xx/index.md`.

**Known mismatches to fix.** Do not just delete a claim: if the website doesn't
support it, **ask the user** whether it is true and should be added to the
website, or removed from the CV.

| CV says now | Website says |
| --- | --- |
| "Developed and maintained MCCL", "Developed MCCL, a C++ real-time motion control platform" | Helped maintain MCCL (a 5-person team built it). Took over the Preset Tool (2 people), added CiA 402 PP and CSP modes to the EtherCAT driver, connected both to MCCL, and brought up more than 100 devices for customers (post_11) |
| "Developed quadruped control frameworks combining MPC… WBC… and reinforcement learning" | Teammates built MPC and WBC. The user led a team of four, and built the motor communication (EtherCAT, RS485, LCM), the 500 Hz C++ loop on PREEMPT-RT and the gait state machine (post_09). RL is the panda, not the quadruped (post_15) |
| "torque-controlled four-legged robot stack" | Not stated on the website |
| "Validated… in NVIDIA Isaac Sim and Isaac Lab, including… balance recovery, and climbing" | Simulation was Gazebo and MuJoCo. Isaac appears only in the About page's tool list |
| "Designed semantic mapping pipelines using large language models", "predictive maintenance" | Not on the website |
| "Lead a team of 4 engineers developing autonomous mobile robot systems for hospital logistics" | The team of four works on legged and mobile robots. AMR work on the website is the motion software: EtherCAT drive interface, teleoperation, odometry (post_08) |
| "Built a ROS-based AMR platform… integrating navigation… semantic mapping" | Same as above; navigation and semantic mapping are not on the website |
| Sorter: "YOLOv4", "MODBUS/EtherCAT" | Python, OpenCV, YOLO on GPU, RealSense, Modbus TCP; deployed in a recycling plant; 97% lab, about 83% plant (post_06) |
| Header: "Mechatronics Engineer \| Robotics R&D Engineer" | Website title: "Robotics R&D Engineer" |
| Header link `andresgaona7.github.io/my_website` | `hugo.toml` has no `baseURL`. **Ask the user for the live website address** before using it |

**Also add**

- A link to the website in the header (once the address is confirmed).
- For each project in `sections/projects.tex`, a short link to its post, for
  example `andresgaona7.github.io/posts/post_11/` (using the
  confirmed address). Keep project names consistent with the post titles.
- Results the website supports that the CV lacks: 94% grasp success on 30
  unseen objects (post_05); about 90% lower gantry sync error (post_03);
  60 picks a minute (post_06); a solo G-code interpreter over 9 months
  (post_13).
- Links to public code repos only once they exist (T3–T8); ask the user.

**Build**

```sh
cd /Users/andresgaona/Documents/my_website/curriculum_vitae
export PATH="$PATH:/Users/andresgaona/Library/TinyTeX/bin/universal-darwin"
latexmk -xelatex main.tex
```

The output is `build/main.pdf`. Check it is still two pages and that every
link works.

**Hand over**

1. Show the user the new PDF and a list of every change, with the website
   source for each claim.
2. Only after the user approves, copy `build/main.pdf` over
   `static/andres-gaona-cv.pdf`.
3. `curriculum_vitae/` is not tracked by git yet, and its README mentions a
   `.gitignore` for `build/` that doesn't exist. Ask the user whether to commit
   the CV source to the website repo; if yes, add `curriculum_vitae/build/` to
   the ignore rules first.

**Result:**
2026-12-15: CV rewritten to match the website (two pages, website address in the header and summary; per-project post links left out at the user's request; unsupported claims removed with the user's OK). `curriculum_vitae/.latexmkrc` now copies the built PDF to `static/andres-gaona-cv.pdf`, and `curriculum_vitae/build/` is git-ignored. Nothing committed yet.

---

## T3. New C++ sample: CiA 402 drive state machine

**Why:** the website's strongest claim is real-time EtherCAT motion control, but
MCCL and the Preset Tool can't be published. A small, new, clean C++ project
gives the claim public evidence.

**Important:** write it **from scratch**, from the public CiA 402 standard and
general knowledge only. **Do not open, copy, or paraphrase MCCL, Preset Tool,
EcDriver, or any other code in `info/` or `project_sources/` for this task.**

**Suggested scope** (confirm with the user before starting):

- A CiA 402 drive state machine (Not ready to switch on → Switch on disabled →
  Ready to switch on → Switched on → Operation enabled, plus fault and fault
  reset, quick stop), driven by the control word and read from the status word.
- Profile position (PP) and cyclic synchronous position (CSP) modes.
- A simulated drive that answers like a real one, so it runs anywhere.
- A fixed-rate loop (for example 1 ms) that commands several simulated axes
  in CSP and reports loop timing.
- Modern C++ (C++17 or 20), CMake, unit tests (GoogleTest or Catch2), and a
  GitHub Actions workflow that builds and tests it.
- Optional, ask first: an adapter showing where a real EtherCAT master such as
  the open-source SOEM would plug in.

**Repo name suggestion:** `cia402-drive-control` (ask the user).

**Done when:** it builds, tests pass, the README explains what it shows and
links to post_11, and the user has the push commands.

**Result:**
Done 2026-12-15: `~/Documents/portfolio_code/cia402-drive-control/` (MIT, GoogleTest, 29 tests pass, scan clean, committed locally, not pushed); README has a TODO placeholder for the post_11 link; the user chose to leave it for T10.

---

## T4. Publish the G-code interpreter (post_13)

**Source:** `info/post_13/` (C#, about 51 files, one solution). Post:
`content/posts/post_13/index.md`. The user built this project alone.

**What to show:** the G-code parser and modal state tracking, the arc and
line geometry, and above all **tool radius compensation (G41/G42)** with
line-to-line and line-to-arc intersections.

**Specific notes**

- The motion output went to the company's EtherCAT motion library: replace it
  with an `IMotionOutput` interface and a simulated or "record to file"
  implementation.
- The original HMI is a Windows UI. Ask the user whether to publish the
  interpreter as a library plus a small console or plotting example first,
  and port the UI later.
- Good tests: parse sample programs, check modal state, check compensated
  paths against hand-computed intersections.

**Result:**
Repo prepared and committed locally at `~/Documents/portfolio_code/gcode-interpreter/` (MIT, PathTesting port only; "CNC Drawing" left out as a translation of third-party code). Not yet built or tested: no .NET SDK on this Mac, so the first GitHub Actions run is the first build. README link is the placeholder `PORTFOLIO_POST_URL`. Not pushed.

---

## T5. Publish the PSO auto-tuner (post_03)

**Source:** `info/post_03/03. Gantry parameters optimization/` (C++ tuner,
MATLAB/Simulink models, Python analysis, notebooks) and
`info/post_03/04 SPECTRO/` (C# optical tuner). `10. Valves control` is not part
of the post; ask before using it. Post: `content/posts/post_03/index.md`. The
user did this work alone.

**What to show:** the PSO loop and the three safeguards that made it work on
noisy hardware: the Kalman filter on the error signal, rejection of outlier
trials with a running confidence interval, and the exponential peak fit that
catches slow instability. Plus the time-weighted squared error score.

**Specific notes**

- The gantry tuner called a motion-card driver library and the optical tuner
  called MCCL: replace both with a simulated plant. The MATLAB two-motor
  gantry model, or a Python or C++ port of it, makes a good simulator. Ask
  which language to lead with.
- Only include recorded data if the user confirms it can be published.
- The post's numbers (17.15 → 1.81 counts at 3 Hz, 36.90 → 3.75 at 5 Hz) came
  from the real gantry. The README must not imply the simulator reproduces
  them.

**Result:**
Local repo ready at `~/Documents/portfolio_code/pso-autotuner` (C++17, MIT, 30 tests, simulated gantry; no data, no vendor driver, no SPECTRO code since none is in `info/`). Not pushed yet; README post link is a TODO placeholder.

---

## T6. Publish the point-cloud slicer (post_01)

**Source:** `info/post_01/05. Stereocamera point cloud/` (Python with PCL via
`pclpy`, plus small C++ RealSense experiments, with a large vendored
`third-party/` folder). A sanitized sample already exists at
`static/downloads/point-cloud-slicer-sample/`. Post:
`content/posts/post_01/index.md`.

**What to show:** the slicer algorithm (band selection, boundary tracing,
back-and-forth ordering), surface normals, and the coverage settings.

**Specific notes**

- Start from the existing sanitized sample, and ask the user whether to add
  more from `info/`.
- Do not vendor `third-party/` (OpenCV and the rest); list dependencies
  instead.
- Leave out the robot hand-off over TCP/IP and MCCL. Exporting poses to a file
  is enough.
- Include a small synthetic point cloud so the example runs without a camera.
- After publishing, the website's download link in post_01 could point to the
  repo instead; leave that change to T10.

**Result:** Repo `point-cloud-path-planner` committed locally at `~/Documents/portfolio_code/point-cloud-path-planner/` (stdlib-only Python: slicer with boundary tracing, PCA normals, CSV/JSON/program export, synthetic cloud, 20 unit tests, CI, MIT). Not pushed. README has no website link yet (add in T10).

---

## T7. Publish the waste-sorter vision module (post_06)

**Source:** `info/post_06/20. Recycling machine/` (several YOLO variants in
Python and C#, a Modbus test, logs, released builds). Post:
`content/posts/post_06/index.md`. The user built the vision module and the
picking logic; the mechanical team built the robot and its low-level motion
control.

**What to show:** GPU YOLO detection, the confidence, overlap and
minimum-distance filters, depth from RealSense, timestamping across the
camera, depth and robot clocks, the Modbus message layout, and
conveyor-tracking pick feasibility.

**Specific notes**

- Ask the user which of the YOLO folders is the final version before
  starting.
- **Do not publish plant images, logs, the dataset, or the trained weights**
  unless the user confirms in chat. Use a public sample image or a
  placeholder, and document how to plug in your own weights.
- Check the licenses of any YOLO code copied from GitHub. Link to the
  upstream repo instead of copying it where possible.
- Replace the Modbus link to the motion side with a simulated receiver.

**Result:**

Local repo `~/Documents/portfolio_code/waste-sorter-vision` (commit 86f6ba8, MIT), from `VC_Released`; conveyor tracking and the min-distance filter re-created and labelled as new; no weights or plant data; README post link is a `TODO-WEBSITE-URL` placeholder for T10; not pushed.

---

## T8. Publish the satellite tracker (post_07)

**Source:** `info/post_07/30. Satellite positioning/` (Python wrappers, a
comparison tester, an OpenGL viewer, a C# version). Post:
`content/posts/post_07/index.md`. The user built this; the antenna team built
the mount and ran the antenna test.

**What to show:** look-angle calculation (azimuth and elevation from a ground
station), the comparison tester against public trackers, and the 3D viewer.

**Specific notes**

- **Do not commit `SGP4_V7.9_WIN64_PublicRelease.zip` or its DLLs.** Ask the
  user whether to keep an optional adapter for that library (users download
  it themselves) and default to an open-source SGP4 package, as the post's
  re-creation video already does.
- Remove anything that names the employer or the antenna program.
- This is a lower-priority project for robotics roles. Ask the user whether to
  do it at all.

**Result:**
2026-12-15: Local repo `~/Documents/portfolio_code/satellite-tracker` (MIT): Python on the open-source `sgp4` package, plus an optional SAA adapter (users download the library themselves), comparison tester with the 3 logs, vispy viewer, .NET 8 C# port on SGP.NET. All 30 Python tests pass (run with an existing venv that has sgp4); the open-source propagator matches the logged SAA predictions within 0.005°. The C# code is unbuilt until CI runs (no .NET SDK here). README post link is a `TODO-WEBSITE-URL` placeholder. Not pushed.

---

## T9. Draft the GitHub profile cleanup

**Depends on:** T1's result.

The user makes all changes on GitHub; this task only **drafts** them.

1. List the user's public repos and suggest, for each one: keep and pin, keep,
   or make private/archive. Repos such as `world_cup_pool`, `leetcode_boys`
   and `Ann-s-Toy` are unrelated to robotics.
2. Draft a one-line description for each repo to keep.
3. Draft a short profile README (`andresgaona7/andresgaona7`): one sentence on
   who the user is, links to the website and CV, and the pinned repos. Use
   only facts from the website.
4. Give the user the list and drafts. Ask before creating any file.

**Result:** 2026-12-15 (redone after T1–T8): drafts given in chat for the 9 remaining public repos and the 6 unpushed T3–T8 repos (pin all six once pushed), using the website address from the CV header (`andresgaona7.github.io/my_website`). Nothing changed on GitHub; no files created.
**Note, 2026-12-15:** the website repo was later renamed to `andresgaona7.github.io`, so the address in these drafts is now `https://andresgaona7.github.io/`.

---

## T10. Link the code and the CV from the website

**Depends on:** T2, and whichever of T3–T8 and T11–T14 the user has actually pushed to
GitHub. Ask the user for each repo's final URL; don't assume.

**Website address (confirmed 2026-12-15):** `https://andresgaona7.github.io/`.
The website repo was renamed from `my_website` to `andresgaona7.github.io`;
post links are `https://andresgaona7.github.io/posts/post_xx/`. The CV
(`curriculum_vitae/`) already uses this address.

**State before T10 (2026-12-15):** all ten repos in `~/Documents/portfolio_code/`
are pushed to `https://github.com/andresgaona7/<folder-name>` with green CI,
including T12's `panda-rl-walking`.

**Steps**

1. For each published repo, add a link in its post. Use the
   portfolio-post-editor skill. Suggested forms: a `Code` entry in the post's
   `facts:` front matter, or one line at the end of its "Engineering notes".
   Ask the user which they prefer, and keep it the same across posts.
2. post_01: ask whether the download link should point to the new repo.
   Also replace the TODO comment in `~/Documents/portfolio_code/cia402-drive-control/README.md`
   with a link to post_11 (using the confirmed website address), commit it in
   that repo, and give the user the push command.
   post_07: the "Largest difference" table has azimuth and elevation swapped
   (the original logs had swapped headers). Correct values: azimuth 0.10°,
   elevation 0.04°. Fix with the portfolio-post-editor skill (found in T8).
3. Make sure `static/andres-gaona-cv.pdf` is the approved CV from T2.
4. Build (`hugo`), check the changed pages in the browser, and run
   `git diff --check`.
5. Ask the user before committing.

| Post | Repo task |
| --- | --- |
| post_11 (EtherCAT API) | T3 (new sample, not MCCL) |
| post_13 (G-code) | T4 |
| post_03 (PSO tuning) | T5 |
| post_01 (point-cloud paths) | T6 |
| post_06 (waste sorter) | T7 |
| post_07 (satellite tracking) | T8 |
| post_14 (Stewart platform) | T11 (new sample) |
| post_15 (panda RL walking) | T12 |
| post_12 (panda MoveIt 2 grasp) | T13 |
| post_10 (panda gait) | T14 |

**Result:**
2026-12-15: Each of the ten posts has a `Code` row in its `facts:` linking to its repo (`layouts/posts/single.html` now renders a fact's optional `url` as a link; post_11 and post_14 say "new sample, written from scratch"). post_01's zip download is replaced by the repo link (the zip file is still in `static/downloads/`). post_07 azimuth/elevation fixed. All ten READMEs link to their post (committed in each repo). Live CV is the T2 CV with the new address.

---

## T11. New sample: Stewart platform control (post_14)

**Why:** post_14 has no public code. The original operator app called the
company's real-time library and colleagues' kinematics, so it can't be
published. A small, new sample shows the same ideas.

**Important:** write it **from scratch**, from public Stewart platform math and
general knowledge only. **Do not open, copy, or paraphrase anything in
`info/post_14/`, MCCL, or other code in `info/` or `project_sources/`.**

**Post:** `content/posts/post_14/index.md`. The user wrote the operator
application (preset motions, position readout, error handling, keyboard
control, joystick prototype). Colleagues wrote the inverse kinematics and the
coordinated motion. The README must not claim the user wrote the original
kinematics: say plainly that the sample's kinematics are a new, textbook
implementation.

**Suggested scope** (confirm with the user before starting):

- Inverse kinematics for a 6-DOF Stewart platform: from a target pose (x, y,
  z, roll, pitch, yaw) to six leg lengths, with a configurable geometry.
- A reachability check before moving: leg length limits, and reject the pose
  with a clear reason instead of moving.
- Preset motions like the post's: roll, pitch, and a combined vibration
  pattern, run on a separate motion thread with blending between targets, so
  the caller stays responsive.
- A `IPlatformController` interface with a simulated implementation that
  reports leg lengths and the current pose (the position readout).
- Keyboard or joystick axes mapped to a limited range of motion, as a small
  example; keep it testable without a real joystick.
- Optional, ask first: a simple 3D or plot view of the platform.
- Tests: known poses (home, pure heave, pure roll) against hand-computed leg
  lengths; out-of-reach poses rejected; preset motions stay inside limits.

**Language:** the original was C# with WPF. Ask the user whether to use C#
(.NET 8, console or library, no WPF), C++ or Python.

**Repo name suggestion:** `stewart-platform-control` (ask the user).

**Done when:** it builds, tests pass, the README explains what it shows and
links to post_14, and the user has the push commands.

**Result:**
2026-12-15: Local repo `~/Documents/portfolio_code/stewart-platform-control` (commit b3a36a6, MIT, C++17/CMake): from-scratch textbook IK plus Newton FK, reachability check with reasons, per-axis blending, validated roll/pitch/combined presets, 1 ms motion thread with abort, joystick/keyboard mapping, simulated `IPlatformController`, CSV/SVG output. 39 GoogleTest cases pass locally (also clean under ThreadSanitizer); scan clean. README post link is a `TODO-WEBSITE-URL` placeholder for T10. Not pushed.

---

## Panda tasks (T12–T14): shared notes

The panda code was written at work with a team, so the *Ask about the right to
publish* rule applies: **ask the user to confirm they may publish it before
preparing each repo.** The goal is **not** the whole stack: only the part that
backs up the post, small enough to read in an afternoon, and runnable without
the robot.

**Source:** `/Volumes/q200/andres/panda_ws/` (external drive). Read it; never
edit it, and never copy from it into the website repo. It holds
`panda_v1_ws` … `panda_v4_ws`, `handoff_2026-11-24`, and `docker_images`.
`panda_v4_ws/README.md` maps the current version.

- **Do not copy** `credentials/`, `.env` files, Docker images, `build/`,
  `install/`, `log/`, `cache/`, `recordings/`, logs, motor manuals, or vendor
  SDKs. Never copy a `.git` folder (`panda_hardware` is its own Git repo).
- **CAD, meshes and the full URDF** were made by the mechanical team. Ask
  before publishing them. If they can't be published, use a simplified model
  (boxes and cylinders with the same joints and similar masses) and say so in
  the README.
- **Third-party code** (for example `dog_motion/third_party/AI4Animation*`):
  don't vendor it; link to it and list it as a dependency. Check its license
  before using any output derived from it.
- The real robot is still under test: the README must not claim more than the
  post (for example, RL walking runs in simulation; no real-floor walking yet).
- Use Docker or plain Python/CMake so it runs on Linux; say in the README if
  macOS isn't supported (ROS 2, Gazebo).
- The usual steps from *How to prepare a repo for publishing* apply (scan,
  README with a link to the post, license, local commit, push commands).

## T12. Panda RL walking policy (post_15)

**Post:** `content/posts/post_15/index.md` (read its "Engineering notes" and
"What I contributed"). **Likely source:** `panda_v4_ws/design_v2/`
(`robot_dog_rl`, `robot_dog_mujoco`, `panda_description`) and the walking node
in `hardware_stack/panda_hardware/`. Inventory first and show the user.

**What to show:**

- The MuJoCo training environment: observation (robot state plus the next part
  of the reference walk), action (offsets on the 20 joint targets), the
  imitation and staged rewards, and the domain randomization (masses,
  inertias, center of mass, the up-to-1.7 kg cover).
- Training with Stable-Baselines3 PPO (two 128-unit hidden layers), and an
  evaluation script that plays a policy.
- The export check: the ROS 2 node's output compared with the training
  environment's. A small standalone version of that check is enough; the full
  ROS 2 stack is not needed.
- One small reference walk so training starts without the motion pipeline.

**Ask the user:** whether to include a trained policy file (small, and shows
the result), and which reference motions may be published.

**Repo name suggestion:** `panda-rl-walking` (ask).

**Result:**
2026-12-15: Local repo `~/Documents/portfolio_code/panda-rl-walking` (commit bf60712, MIT): trimmed env, rewards, randomization, speed command, staged SB3 PPO, NumPy export and export check, on a simplified 20-joint model and a procedural three-feet-down walk (no CAD, no AI4AnimationPy output since it is CC BY-NC, no trained policy file). 28 tests pass on ws_two in the `robot-dog-rl` image; stages 1–3 trained there (walks 0.05–0.22 m/s on the simplified model, results in README). README post link is a `TODO-WEBSITE-URL` placeholder. Not pushed; scratch copy and runs left in `ws_two:~/scratch/panda-rl-walking`.

---

## T13. Panda MoveIt 2 grasp pipeline (post_12)

**Post:** `content/posts/post_12/index.md`. **Likely source:** the ROS 2
workspace of the version-three panda (`panda_v3_ws/`, and possibly its
`docker/` folders). Find the MoveIt config, the MTC pick-and-place node, the
trajectory executor and the reachability test; ask the user if unsure.

**What to show:**

- The MoveIt Task Constructor pick-and-place pipeline with the grasp search
  (IK solutions and grasp angles, near-duplicate removal, flipped palm).
- The C++ trajectory executor: smoothing, speed limits, waiting for arrival,
  and the timeout report. It should have unit tests that run without ROS
  hardware (a fake arm).
- The reachability test over the 5 cm grid, and a script that plots its result.
- The collision setup that lets the gripper touch the bamboo.
- A launch file that runs it in RViz with MoveIt's fake controllers.

**Robot model:** only the arms, hands, torso and head, simplified if the
meshes can't be published (see shared notes).

**Repo name suggestion:** `panda-moveit-grasp` (ask).

**Result:**
2026-12-15: Local repo `~/Documents/portfolio_code/moveit-bamboo-grasp` (commit 04cd2ec, MIT, ROS 2 Jazzy). Executor smoothing, speed limit and arrival/timeout check come from `panda_v3_ws`; the MTC pipeline, grasp search and reachability test were not on the drive and are re-created, labelled new; simplified box-and-cylinder model. 23 core tests pass locally; the ROS build and MoveIt runs have not been run yet (they run in CI). README post link is a `TODO-WEBSITE-URL` placeholder. Not pushed.

---

## T14. Panda balance-aware gait (post_10)

**Post:** `content/posts/post_10/index.md`. **Likely source:**
`panda_v3_ws/` (version-three software). Ask the user where the gait code
lives if it isn't obvious.

**What to show:** the balance-aware gait the user built: the sideways body
shift, the check that the center of mass is inside the support triangle (and
by how much), the paw swing paths and timing, and the joystick-driven version.
Plus the joint-limit check of each paw path before it runs.

**Keep it small:** a library plus a planar or 3D plot example showing the
center of mass and support triangle for each step is enough; leave out the
ROS 2 workspace's supervised startup, the motor and sensor drivers, and
Gazebo, unless the user asks. Good tests: a center of mass inside or outside a
given triangle, the stability margin, and a stride that fails the joint-limit
check (like the post's 150 mm case).

**Repo name suggestion:** `panda-balance-gait` (ask).

**Result:**
2026-12-15: Local repo `~/Documents/portfolio_code/panda-balance-gait` (commit e637db9, MIT, C++17): adapted from the user's v3 gait code (`standing_com_identification`, `lateral_shift_cmd_vel_gait`) with the user's OK to publish; simplified made-up robot model replaces the URDF/MoveIt kinematics; 30 GoogleTest tests pass locally, scan clean. README post link is a `TODO-WEBSITE-URL` placeholder for T10. Not pushed.

---

## Not planned

Ask the user before starting any of these.

- **post_11 MCCL and the Preset Tool:** never publish. T3 replaces them with
  new code.
- **post_04 SCARA vision tool** (`info/post_04/`, about 1,800 C# files): most of
  the vision tool was a colleague's work, and it is tied to MCCL.
- **post_14 Stewart platform** (`info/post_14/`): never publish the original;
  T11 replaces it with a from-scratch sample.
- **post_02 VR teaching**: only two small Python scripts survive, from a team
  project.
- **post_05, post_08, post_09**: no code in `info/`.
- **The rest of the panda stack** (drivers, supervised startup, Gazebo, motor
  tests): out of scope; T12–T14 publish only the parts that back up each post.
