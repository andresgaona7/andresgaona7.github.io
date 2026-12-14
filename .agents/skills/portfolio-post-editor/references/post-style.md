# Portfolio post style reference

Use this guide after reading the target post, its matching `info/post_xx/` folder, and `content/posts/post_01/index.md`.

## Narrative shape

The strongest reusable progression from `post_01` is:

1. **Immediate project summary** — what the prototype turned into what, who it served, and what was tested.
2. **Problem in plain language** — the practical limitation that motivated the work.
3. **Concept explanation** — a short introduction to the one idea a new reader must understand.
4. **How it works** — a visual or concise sequence from input to physical result.
5. **Main technical challenge** — the difficult engineering judgment, not merely the largest library or file.
6. **Evidence and applications** — authentic images, video, experiments, and what they demonstrate.
7. **Results with boundaries** — measured values when available; careful observations and limitations otherwise.
8. **How I built it** — a first-person account of the implementation stages and technology choices.
9. **My contribution** — ownership, collaboration, mentorship, and pre-existing work stated precisely.
10. **Why it matters** — the capability demonstrated and what the user learned or connected technically.

This is a menu, not a mandatory template. Combine overlapping sections and remove empty ones.

## Voice

Aim for confident, specific, and approachable prose.

Prefer:

- “I built the perception and path-planning pipeline in stages.”
- “The difficult part was deciding which measured points belonged to a usable trajectory.”
- “The robot moved the camera; a human operator reviewed the imagery.”
- “In one recorded run, the path appeared after about 1.5 seconds. This was an observation, not a formal benchmark.”

Avoid:

- “The recovered archive contains several implementation artifacts.”
- “The following table enumerates the system components.”
- “A revolutionary solution was successfully developed.”
- “The system dramatically improved productivity” without a measurement.

Use “I” for confirmed individual ownership and “we” only when the group genuinely shared the action. Avoid passive constructions when the actor matters.

## Headings and paragraphs

Use headings that help a visitor follow the engineering story, such as:

- “The problem in plain language”
- “How the system works”
- “The main technical challenge”
- “From calculation to robot motion”
- “What the prototype demonstrated”
- “How I built the system”
- “My contribution”
- “Why it matters”

Keep most paragraphs to one idea. Start technical sections with the outcome or challenge, then explain the implementation. Lists are useful for adjustable parameters, tested results, or precise ownership; prose is better for the project narrative.

## Technical explanations

Introduce a technical term in three moves:

1. give the reader a familiar mental model;
2. connect it to the project;
3. add only the implementation detail needed to understand the decision.

For a processing pipeline, a compact sequence such as “capture → prepare → plan → validate → execute” can orient the reader before the details.

Technology names should support the story. Replace report-style component tables with short stage-based paragraphs when the mapping itself is not the main point.

## Claims and limitations

Label the strength of evidence through the wording:

- **Measured:** give the value, conditions, and method.
- **Observed in a recording:** state that it is an observation, not a benchmark.
- **Remembered by the user:** write a reasonable qualitative statement without artificial precision.
- **Not measured:** state the limitation directly.
- **Prototype scope:** explain what the system did not attempt, especially when a reader might otherwise assume it did.

Do not turn a visual demonstration into a quantitative performance claim.

## Visual character

Use documentary project imagery for authenticity. A strong page can combine:

- one clean lead image derived from real material;
- a simplified pipeline diagram;
- one point-cloud or algorithm result;
- a short video showing simulation and physical execution;
- captions that explain why each visual matters.

Diagrams should use the site's restrained palette, typography, borders, and spacing. Avoid fake depth, cinematic lighting, decorative circuitry, excessive gradients, humanoid-robot imagery, or other common AI-illustration cues.

