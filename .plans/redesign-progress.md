# Redesign progress

All implementation and verification tickets are complete. **WEB-06** remains to do when Andrés has a real homepage photo ready.

| Ticket | Status | Latest note |
| --- | --- | --- |
| WEB-01 | Done | Homepage preview uses one breadth-focused five-project carousel followed by a unified grid of additional robotics projects. |
| WEB-02 | Done | Keep Hugo and replace LoveIt with a small custom theme during WEB-03. This preserves the content model and public URLs while removing the theme dependency. |
| WEB-03 | Done | The homepage, About page, project index, project entries, and taxonomy pages now use site-owned Hugo templates, responsive navigation, asset processing, image rendering, pagination, and light/dark themes. LoveIt is no longer configured or referenced at runtime. |
| WEB-04 | Done | Project entries now combine a breadcrumb, recruiter-readable snapshot, sticky or collapsible contents navigation, consistent media frames, responsive video sizing, readable long-form typography, paired-image handling, and previous/next project navigation without changing the existing technical material. |
| WEB-05 | Done | Verified desktop and mobile layouts, navigation, carousel and theme interactions, all 12 project URLs, 21 bundled videos, the CV and social icons, 133 generated HTML files with no broken local references, JavaScript syntax, and a 138-page production build. |
| WEB-06 | To do | Replace the homepage portrait after Andrés selects a real photo. |

Update the status and latest note as each ticket moves forward. Use **To do**, **In progress**, **Waiting**, or **Done**.

## WEB-02 stack decision

### Decision

Keep **Hugo**, but stop using **LoveIt** as the site's long-term theme. WEB-03 will replace the remaining LoveIt base templates and partials with a small site-owned Hugo layout system. Remove `theme = "LoveIt"` only after the custom layouts produce a complete, verified build.

This is the simpler setup for this repository. The site already uses Hugo page bundles, front matter, taxonomies, data files, shortcodes, resource processing, and relative media paths. Those are useful parts of Hugo rather than reasons to retain LoveIt.

### Comparison

| Option | Benefits | Cost and risk | Conclusion |
| --- | --- | --- | --- |
| Custom Hugo layouts without LoveIt | Keeps all Markdown and page bundles in place; preserves Hugo's fast single-command build; gives full control of the visual system; removes unused theme features and theme-specific markup. | WEB-03 must replace the base page, metadata, header, footer, asset loading, responsive images, taxonomy pagination, contents menu, and the small number of theme partials still referenced by custom layouts. | Chosen. It removes the unnecessary layer without migrating the content model. |
| Move the Markdown to another static-site setup | Could use a JavaScript component ecosystem and a different templating language. | Requires translating Go templates, `home_projects.toml`, shortcodes, image-resource handling, taxonomies, and page bundles; adds a package-manager dependency; requires URL and media regression work with no clear visitor-facing gain. | Rejected for this redesign. Reconsider only if the site later needs application-like features that Hugo cannot reasonably provide. |

### Effect on the existing site

- **URLs:** Keep `/`, `/about/`, `/posts/`, every `/posts/post_##/` project URL, taxonomy URLs, and `/andres-gaona-cv.pdf`. No redirects or front-matter permalink changes are required.
- **Images and video:** Keep each project as a Hugo page bundle. Existing relative MP4 sources and project image paths continue to publish below the same project URL. The `image-pair` shortcode will be reimplemented locally before LoveIt is removed.
- **Markdown:** Keep the current project files and front matter. No content conversion is required.
- **Build workflow:** Continue using the installed Hugo Extended build and `hugo --minify`. No Node package install or framework migration is added.
- **Implementation boundary:** LoveIt's visual and helper dependencies will be replaced behind the existing content and URLs. The removal is complete only when homepage, About, project index, project entries, taxonomy pages, themes, images, videos, and the production build pass WEB-05 checks.

## Image and media TODO

- [ ] Replace the homepage illustration with a real professional robotics photo when Andrés selects one.
- [ ] Review or replace the About page portrait with a natural, lightly edited professional photo.
- [ ] Audit the strongest projects for real hardware photos, test setups, system diagrams, plots, videos, and software screenshots.
- [ ] Replace generic-looking project covers with visuals from the actual project where sharing permits.
- [ ] Add descriptive captions to important project images, diagrams, and videos.
- [ ] Create a professional social-preview image for LinkedIn and other link previews.
