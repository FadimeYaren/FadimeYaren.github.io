# FadimeYaren.github.io — Shared agent instructions

Technical lead Fadime Yaren Durmuş must approve any role changes.

- **ChatGPT** coordinates work and handles architecture and technical review.
- **Codex** handles functionality, security, localization, testing and automation.
- **Antigravity** handles visual design, frontend, illustrations and responsive design.

## Task initialization

Before starting any authorized task, complete these checks in order.

1. Read `AGENTS.md`, the approved `DESIGN.md` once available, and the corresponding GitHub Issue.
2. Verify the repository, branch, baseline commit, task dependencies and working tree status.
3. Confirm file ownership and acceptance criteria.
4. Review existing task reports and relevant completed work. Read other agents’ reports before starting work that depends on their results.

If requirements conflict or prerequisites are missing, stop and report the blocker.

## 1. Architecture

Preserve the existing HTML, CSS, JavaScript and JSON architecture and GitHub Pages compatibility. Obtain approval before introducing frameworks, external dependencies, paid services or build systems.

## 2. Content integrity

The original blog articles belong to the author. Never rewrite, shorten, correct, remove or otherwise change original article text or titles without explicit approval. Improve visual presentation only within the authorized scope. Keep translations separate from originals and have them reviewed before publication.

Preserve all existing articles, portfolio projects, PDFs and working links. Never invent project achievements or features.

### Automated content protection

Maintain a verified baseline of original blog titles and article text. For every change affecting blog pages, run an automated integrity check against that baseline. Compare originals separately from translations. Any unexpected change to an original title or article text fails the content integrity acceptance criterion.

## 3. Product requirements

- Retain Games, Blog and Portfolio as the three primary sections.
- Preserve both purple themes and a consistent artistic identity.
- Use mobile-first responsive design.
- Maintain Turkish (TR), English (EN) and German (DE) support. Design for additional languages and right-to-left (RTL) layouts.
- Do not add a CV or timeline page.
- Follow `DESIGN.md` once approved.

## 4. Parallel development

Use GitHub Issues as the central task record. Before implementation, verify dependencies and identify the agent responsible for each file. Work on one authorized task per agent, using separate branches and isolated workspaces. Never edit files assigned to another active agent. If changes overlap, stop and report the affected files and tasks. Do not invent requirements or expand scope.

- Branch format `type/web-NNN-short-description`
- Commit format `type(WEB-NNN): imperative summary`

### Agent coordination and handoff

Use GitHub Issues and approved repository documentation as the shared source of truth. Do not duplicate completed work. Never assign tasks to other agents or launch them without explicit authorization.

## 5. Quality and verification

Keep solutions simple (KISS), avoid duplicated logic (DRY) and build only what is needed (YAGNI). Separate concerns and apply secure-by-design principles.

Verify content integrity, existing functionality, both themes, localization, mobile responsiveness, accessibility, security and internal links. Run regression tests. Record evidence and distinguish passed, failed, blocked and unexecuted checks. Never report an unexecuted test as passed.

## 6. Images and illustrations

Use original or appropriately licensed images. Never copy copyrighted Pinterest images directly into the site. Optimize image sizes and provide appropriate alternative text.

## 7. Security and authorization

Access only the selected FadimeYaren.github.io repository. Do not access personal files, credentials or other projects. Never expose secrets or tokens.

Obtain explicit authorization before committing, pushing, creating pull requests, merging, deploying, modifying workflow permissions or closing issues. Never bypass approval requirements.

### Production protection

- Never develop directly on `main`.
- Preserve existing public URLs, SEO verification files and compatibility with existing saved game data.
- Publish to production only after all applicable tests pass and the technical lead gives final human approval.
- Never bypass required CI checks. Never merge or deploy automatically.

## 8. Centralized reporting

Prepare every report in Markdown for the corresponding GitHub Issue. Include all fields below so another agent can continue from the record.

Publish task reports to GitHub only with explicit authorization. In every handoff report, include the current commit hash and explicitly identify blockers and interface changes, even when there are none.

- **Task ID**
- **Agent**
- **Status**
- **Branch and base commit**
- **Changed files**
- **Completed work**
- **Actual test results and evidence** including commands, outcomes and checks left unrun
- **Remaining risks**
- **Blockers**
- **Next recommended action**
- **Türkçe öğrenim raporu** — Önemli mühendislik kararlarını ve gerekçelerini kısaca Türkçe açıklayın.

## 9. Approval and completion

Backlog → Ready → In Progress → Ready for Review → Changes Requested or Approved → Merged → Done

If changes are requested, revise the work and return it for review. Only approved work may proceed to merge with explicit authorization. Only Fadime Yaren Durmuş, as technical lead, can give final human approval. AI review cannot substitute for independent human review.
