# Portfolio content improvement plan

This phase turns the existing portfolio into recruiter-readable evidence of Andrés's engineering work. It follows the content recommendations in `website-recruiter-feedback.md` while preserving the current visual system and public project URLs.

## Editorial standard

Every project should let a recruiter understand the following in about 20 seconds:

- the engineering problem and why it mattered;
- Andrés's role, ownership, and individual contributions;
- the project period, team context, hardware, and software;
- the main technical decisions and trade-offs;
- how the system was validated;
- measurable results with an honest baseline and time period;
- available evidence and any NDA limits.

Use this narrative order for the full case study: **problem → role → solution → decisions → validation → results → evidence → lessons**. Distinguish personal contributions from team or company outcomes. Never invent missing facts; mark them as unknown, confidential, or pending confirmation.

## Tickets

| Ticket | Action | Done when |
| --- | --- | --- |
| CONTENT-01 | Audit terminology and unsupported claims | Spelling, ROS 2 naming, CSP/PP/CoE terminology, RTX naming, device counts, percentages, dates, and ambiguous claims are listed with their source pages and required corrections or evidence. |
| CONTENT-02 | Establish the project case-study template | A reusable structure and intake form cover role, dates, team, responsibilities, stack, problem, decisions, validation, results, evidence, lessons, and NDA limits. |
| CONTENT-03 | Define career positioning | Current employment dates/status, years of experience, target roles, location, work authorization, relocation/remote preferences, and availability are confirmed. |
| CONTENT-04 | Rewrite the About page and skills | The About page removes recruiter-directed and generic language, prioritizes strong technical signals, groups skills clearly, uses official degree names, and adds verified leadership or ownership evidence. |
| CONTENT-05 | Rewrite the MCCL case study | `/posts/post_11/` follows the approved case-study structure and accurately explains EtherCAT, CoE, CSP, PP, RTX, 84/84+ devices, compatibility results, customer impact, validation, and Andrés's ownership. |
| CONTENT-06 | Rewrite the quadruped platform case study | `/posts/post_09/` explains Andrés's control and integration work, interfaces, timing claims, validation duration, engineering decisions, and measurable outcomes. |
| CONTENT-07 | Rewrite the AMR case study | `/posts/post_08/` consistently uses ROS 2 and explains Andrés's ownership across navigation, EtherCAT actuation, odometry, semantic mapping, validation, and results. |
| CONTENT-08 | Rewrite the pick-and-place case study | `/posts/post_12/` clarifies Andrés's role in the ROS 2/MoveIt 2 pipeline, planning decisions, collision modeling, grasp validation, reachability tests, failures, and outcomes. |
| CONTENT-09 | Rewrite the robotic waste sorter case study | `/posts/post_06/` explains Andrés's contribution to vision, conveyor tracking, and robot integration; defines the accuracy, FPS, and cycle-rate measurements; and links safe evidence. |
| CONTENT-10 | Rewrite the bionic panda case study | `/posts/post_10/` separates personal and team work and explains behavior design, control choices, simulation-to-real validation, outcomes, and NDA boundaries. |
| CONTENT-11 | Rewrite the robotic grasping case study | `/posts/post_05/` defines Andrés's ownership, dataset and augmentation work, model decisions, PSO use, physical experiments, accuracy, grasp success, inference comparison, and evidence. |
| CONTENT-12 | Rewrite the vision-guided manipulation case study | `/posts/post_04/` explains the controller/vision architecture, coordinate transformations, Andrés's role, hardware and software, validation, and results. |
| CONTENT-13 | Rewrite the smart tuning case study | `/posts/post_03/` explains the tuning problem, optimization approach, Andrés's ownership, comparison baseline, commissioning impact, validation, and results. |
| CONTENT-14 | Rewrite the automatic path-generation case study | `/posts/post_01/` explains the point-cloud pipeline, planning decisions, industrial controller integration, Andrés's role, validation, limitations, and outcomes. |
| CONTENT-15 | Rewrite the AR/VR robot-teaching case study | `/posts/post_02/` explains the teaching workflow, Andrés's contribution, interaction and digital-twin decisions, evaluation method, and measurable benefit. |
| CONTENT-16 | Rewrite the antenna-tracking case study | `/posts/post_07/` explains the sensing/control problem, Andrés's role, hardware, control approach, tracking validation, accuracy or reliability, and results. |
| CONTENT-17 | Rewrite homepage positioning | The homepage states verified experience, employer value, target work, and a concise proof line while retaining Download CV and Contact as the main actions. |
| CONTENT-18 | Improve project evidence and captions | The strongest projects link all shareable code, videos, papers, patents, presentations, or demos, and important media has descriptive context or captions. |
| CONTENT-19 | Fix metadata and search information | The site has a professional title and description, the correct production URL, useful page descriptions, and a social-preview image task that can be completed when the asset is ready. |
| CONTENT-20 | Run the final content review | Every page is checked for accuracy, consistency, scannability, unsupported claims, ownership language, links, mobile readability, and a clean production build. The recruiter content checklist is updated. |

## Sequence

1. Complete CONTENT-01 and CONTENT-02 before rewriting posts.
2. Gather CONTENT-03 facts while collecting project intake forms.
3. Rewrite the five flagship projects first: CONTENT-05 through CONTENT-09.
4. Review the flagship format before applying it to CONTENT-10 through CONTENT-16.
5. Complete About, homepage, evidence, and metadata tickets after the underlying facts are confirmed.
6. Finish with CONTENT-20.

CONTENT-05 through CONTENT-09 correspond to the five projects currently featured in the homepage carousel. They receive the deepest first pass because recruiters are most likely to open them.

## Working rules

- Work on one project ticket at a time so factual questions remain manageable.
- Copy `.plans/project-content-intake.md` for each project and answer what is known.
- Use `Unknown`, `Needs confirmation`, or `Confidential` instead of estimating facts.
- Preserve technical depth, but lead with the result and Andrés's contribution.
- Keep article publication dates separate from real project dates.
- Record the source for every metric and explain what it measures.
- Confirm potentially sensitive company information before publishing it.

