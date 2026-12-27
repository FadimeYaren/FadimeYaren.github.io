# FadimeYaren.github.io — Shared agent instructions

Technical lead Fadime Yaren Durmuş must approve any role changes.

## Operating model — Supervised autonomy

Approved by the technical lead on 2026-12-27 for this personal website only. The standing authorization below replaces per-operation approvals for routine in-scope work. It does not apply to Pangea Law, the agent laboratory or any other repository. The technical lead may revoke or narrow it at any time. Existing tool permissions, sandbox boundaries and platform approval prompts still apply; do not attempt to bypass them. This policy becomes the shared repository rule after human-approved merge.

- **ChatGPT** coordinates work and handles architecture and technical review.
- **Codex** handles functionality, security, localization, testing and automation.
- **Antigravity** handles visual design, frontend, illustrations and responsive design.

## Task initialization

Before starting any authorized task or bounded work package, complete these checks in order.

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

Use GitHub Issues as the central task record. Before implementation, verify dependencies and identify the agent responsible for each file. Work on one authorized task or bounded related work package per agent, using separate branches and isolated workspaces. A package must list its task IDs, dependencies, individual acceptance criteria, file ownership and expected baseline; use a designated lead task ID in branch and commit names, with all covered IDs traceable in the PR. Never edit files assigned to another active agent. If changes overlap, stop and report the affected files and tasks. Do not invent requirements or expand scope. Complete dependencies in order; parallelize only independent work. Do not mark previously analyzed tasks Done without checking their acceptance criteria and evidence.

- Branch format `type/web-NNN-short-description`
- Commit format `type(WEB-NNN): imperative summary`

### Agent coordination and handoff

Use GitHub Issues and approved repository documentation as the shared source of truth. Do not duplicate completed work. ChatGPT may prepare, assign and coordinate approved in-scope tasks with the established agents under the standing authorization, subject to actual available tools. Agents may start only with a clear task/package, owner, scope and baseline. Do not launch unrelated agents or delegate beyond the approved roles. If direct launch or synchronization is unavailable, use a human-transferred prompt or an approved local issue snapshot; distinguish a proposed assignment from an actual start. Ordinary in-scope implementation/test errors may be diagnosed, fixed and retested without asking again. Stop for scope conflicts, missing prerequisites, unresolved failures or requests for broader access.

## 5. Quality and verification

Keep solutions simple (KISS), avoid duplicated logic (DRY) and build only what is needed (YAGNI). Separate concerns and apply secure-by-design principles.

Verify content integrity, existing functionality, both themes, localization, mobile responsiveness, accessibility, security and internal links. Run regression tests. Record evidence and distinguish passed, failed, blocked and unexecuted checks. Never report an unexecuted test as passed.

## 6. Images and illustrations

Use original or appropriately licensed images. Never copy copyrighted Pinterest images directly into the site. Optimize image sizes and provide appropriate alternative text.

## 7. Security and authorization

Access only the selected FadimeYaren.github.io repository. Do not access personal files, credentials or other projects. Never expose secrets or tokens.

### Standing authorization — routine work

Within the approved website scope and task/package boundaries, the coordinator and designated agents may, without a new per-operation user approval:

- Create and update GitHub Issues, task records and concise handoffs; coordinate approved tasks in the established roles.
- Create isolated task branches from verified baselines; implement, diagnose and correct in-scope changes; run existing tests and ordinary authorized checks.
- Review and revise work. After relevant checks pass and technical review is recorded, stage only reviewed files, commit, push the assigned branch and open a PR to main. No direct main writes. If an agent cannot use Git write tools, report the limitation for an authorized human or coordinator to handle; never broaden permissions.
- Close a completed Issue only after applicable acceptance criteria, evidence, required documentation, human merge approval and actual merge/post-merge verification are confirmed. For non-code tasks record the equivalent approved deliverable and evidence.

Review must occur before committing/pushing reviewed changes under this routine policy; an agent's own review is not independent human approval. Changes requested after review must be verified again. Failed, blocked or unexecuted required checks do not count as passes. Actual remote CI may necessarily occur after PR creation; it must pass before merge. Do not claim a tool action or agent start that did not happen.

### Reserved decisions — explicit technical lead approval

Obtain separate explicit approval for every merge, production publication/deployment, architecture or product scope change, new dependency/framework/paid service, original content or translation publication change, role change, security or access change (including credentials, workflow permissions, branch protection, network or sandbox settings), destructive operation (including deletion, reset or force push), or expansion of the standing authorization. Ordinary workflow edits are limited to the separately approved task scope and must not change permissions or deployment behavior without explicit approval. Never bypass an approval or a platform security restriction. Report a blocker rather than working around it.

### Production protection

- Never develop directly on `main`.
- Preserve existing public URLs, SEO verification files and compatibility with existing saved game data.
- Publish to production only after all applicable tests pass and the technical lead gives final human approval.
- Never bypass required CI checks. Never merge or deploy automatically.

## 8. Centralized reporting

Prepare every report in Markdown for the corresponding GitHub Issue. Include all fields below so another agent can continue from the record.

Publish routine in-scope task reports to GitHub under the standing authorization. Keep successful handoffs concise; preserve detailed test evidence in the Issue, PR or CI logs. Use Turkish for learning and coordination reports and English for code, branch and commit names. Never publish credentials, private paths or unrelated personal/project information. In every handoff report, include the current commit hash and explicitly identify blockers and interface changes, even when there are none. Include all covered task IDs for work packages. Do not imply that automatic agent communication exists unless verified.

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

If changes are requested, revise the work and return it for review. Routine technical review, commit, push, PR creation and verified completion records are covered by standing authorization. Only work with all applicable checks passing may proceed to merge, and every merge still requires explicit technical lead approval and human action. Only Fadime Yaren Durmuş, as technical lead, can give final human approval. AI review cannot substitute for independent human review. Record any automatic hosting behavior associated with a merge before approval; do not independently initiate production deployment.
