---
name: portfolio-post-editor
description: Create or revise Hugo project portfolio posts in this repository using post_01 as the reference for voice, presentation, evidence handling, and interactive fact gathering. Use when editing a project post, turning an info/post_xx archive into an accessible case study, or aligning another post with the post_01 style. Do not use for unrelated blog posts or general site styling.
---

# Portfolio Post Editor

Turn the user's project material into an authentic, beginner-friendly engineering portfolio case study. Preserve the factual boundaries of the evidence while making the work, decisions, and contribution easy to understand.

## Reference material

Before drafting or making substantial edits:

1. Read the target post and inspect its matching `info/post_xx/` directory.
2. Read `content/posts/post_01/index.md` as the living reference for voice and presentation.
3. Read [references/post-style.md](references/post-style.md) for the reusable patterns extracted from that post.

Treat `post_01` as a style reference, not a structure that every project must copy. Keep sections that clarify the target project and omit sections that do not have meaningful content.

## Establish the facts

Inventory the available source code, documents, images, diagrams, and videos before deciding what the post can claim. Use source files to understand the implementation, but do not assume that every experiment in the archive was part of the final system.

Maintain a clear distinction between:

- facts visible in preserved material;
- details supplied from the user's recollection; and
- interpretations or inferences.

Never invent metrics, results, responsibilities, tools, or system behavior. When an important detail is missing or conflicting, interview the user one short question at a time. Ask about the project goal, tested applications, hardware, software, technical challenge, contribution, results, limitations, collaborators, and duration only when the existing material does not already answer them.

If the user does not remember a detail, write around that uncertainty honestly. Prefer a bounded statement such as “the prototype was not formally benchmarked” over an unsupported estimate.

## Write as a portfolio case study

Lead with what the project accomplished and why it mattered. Use clear first-person language for the user's work: “I built,” “I implemented,” “I tested,” or “I learned.” Use neutral language for shared work and identify mentorship or pre-existing hardware when relevant.

Write for a technically curious reader who may not know the field:

- explain unfamiliar concepts with short concrete analogies;
- introduce jargon only when it helps the story;
- keep paragraphs focused and scannable;
- use descriptive, story-driven headings;
- emphasize the problem, engineering decisions, central challenge, validation, contribution, and limitations;
- prefer a narrative progression over a component inventory or report-style technology table.

Do not make the post sound like a research report, internal archive audit, résumé bullet list, or marketing pitch. Avoid repeated claims, inflated adjectives, and vague phrases such as “cutting-edge” or “state-of-the-art.”

Use the technology stack to explain how the system was built, not merely to list tools. When preserved code covers only part of the final integration, describe the complete system from the user's confirmed account and state the source boundary briefly only when it prevents a misleading claim.

## Present evidence and media

Prefer authentic project material. Select frames from provided videos when they explain the workflow better than an existing still image. Preserve useful captions and explain what the reader should notice.

Audit every image the post already uses, not only the ones you add, even when the text is the only thing that needs work. That includes the `featuredImage` in the front matter (shown as the page header and on project cards), every image in the body, and the `poster` of each `project-video`. Open each one and ask whether it is documentary footage of this project. Promotional composites, stock photos, slide graphics, staged renders, and anything that looks AI-generated should be replaced. Use a frame or crop from the project's own videos or photos in `info/post_xx/` instead. Name the replacement `cover-authentic.webp` (as in `post_01`), and give each video its own poster taken from that video rather than reusing the cover. Keep the replaced file, and tell the user it is no longer used. If no authentic replacement exists, tell the user instead of keeping the image silently.

For a tall, stacked diagram, draw it about 560 px wide with text large enough to read on a phone, and name it `*-portrait.svg`. The site CSS shows those full width on phones and limits them to 480 px on desktop.

When a diagram needs improvement, favor a restrained SVG or other editable, code-native graphic that matches the site's typography and spacing. It should look intentionally designed, technically legible, and consistent with the website—not glossy, illustrative, or visibly AI-generated.

Do not generate synthetic project imagery unless the user explicitly requests it. Do not present reconstructed or illustrative visuals as documentary evidence.

Remove or crop employer or institution branding when the user requests it and the edit can be made without misrepresenting the underlying result. Do not reintroduce names or logos the user has explicitly excluded.

Treat source code as supporting evidence rather than automatic public content. If a code sample would improve the post, create a small sanitized educational example only when requested or clearly authorized. Exclude organization-specific configuration, proprietary dependencies, credentials, networking details, and robot-control commands that should not be published.

## Edit safely

Preserve the site's existing design language and Hugo conventions. Reuse established shortcodes, media wrappers, and project-page patterns before adding new ones. Keep unrelated working-tree changes intact.

Make the smallest coherent set of changes needed for the requested post. Do not publish, commit, or modify other posts unless the user asks.

## Verify the result

Before calling the post finished:

1. Check the edited text against the available evidence and the user's answers.
2. Run the appropriate Hugo build and `git diff --check`.
3. Inspect the rendered target page in the browser at a representative desktop size.
4. Check narrow/mobile rendering when media, tables, diagrams, navigation, or layout changed.
5. Confirm that captions, downloads, images, videos, anchors, and links work.
6. Confirm that the cover, every body image, and every video poster passed the image audit above, and check the cover on the projects list page too.
7. Review the final section sequence as a reader unfamiliar with the topic.

Report what changed, what was verified, and any remaining factual or media limitation. Ask for additional information only when it would materially improve accuracy or the portfolio story.

