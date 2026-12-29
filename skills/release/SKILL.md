---
name: release
description: Cut a release: pin the candidate, stage and smoke-test the exact artifact, get the owner's and an independent verifier's sign-off, promote without rebuilding, tag, and verify publication.
disable-model-invocation: true
---

# Release

Written after the ideas in the Craft release process (storytold/craft-contrib), adapted to one owner and an independent verifier.

The rule that everything here serves: **what reaches users is exactly what was tested.** Never promote "whatever is on main now", never rebuild at promotion, never overwrite a published artifact, never reuse a version number.

Every publishing step (promoting a deployment, publishing a package, pushing a tag, creating a release) needs the owner's explicit go, given for this version.

Read the reference for the target before starting: [references/vercel.md](references/vercel.md) for a site on Vercel, [references/packages.md](references/packages.md) for an npm package or a Rust crate. A project with both does both, with one candidate commit.

## 1. Readiness

- The candidate is a **commit on the default branch** whose CI is green. Record its full SHA.
- List the pull requests merged since the last tag (`git log <last-tag>..<sha>`, `gh pr list --state merged --search "merged:>..."`).
- Pick the version by semantic versioning from what they changed: a breaking change is a major, a new capability a minor, fixes a patch. Check that the version has never been used (tags, the registry, GitHub releases).
- Open a narrow **version pull request** containing only: the version bump in the manifests, the `CHANGELOG.md` section (call the Skill tool with "keel:docs-conventions" for the format; in the docs language), and nothing else. Its body (English) holds the **plan**: version, pull requests, what will be tested. The owner merges it; its merge commit becomes the candidate, and from then on the **release record** below lives in one comment on that merged pull request, edited as the release advances.

## 2. Stage the candidate

Build the candidate **once**, from the pinned commit, somewhere users do not reach:

- a site: the deployment Vercel builds for that commit, which is not production yet;
- a package: `npm pack` or `cargo package` producing the exact tarball or crate file that will be published.

Record in the release record: commit SHA, CI run, artifact identity (deployment ID and URL; tarball name and sha256). If any of these change later (a dependency, a build input, a config), everything below runs again.

A staged deployment is often behind a login. How to reach it, and how the secret is handed over without being pasted, is in `references/vercel.md`. Access details (secrets, share links) never go into the record, the pull request or a log.

## 3. Verify the staged artifact

- **Smoke test the artifact itself**, not a source build: run the e2e suite against the staged deployment with the `e2e-staged` command in `AGENTS.md` (`E2E_BASE_URL=<url> ...`), or install the packed tarball into a clean project and exercise its public interface. A run split by an outside block (a firewall challenge, a rate limit) is reported as split, both parts with their counts, never as one clean run.
- **Core tasks by hand** (through the browser): launch, the critical flows in `docs/ux/flows.md`, and every flow the merged pull requests touched.
- **A quick UX pass** on what changed: call the Skill tool with "keel:ux-review" on the staged URL, scoped to the merged UI changes. High findings hold the release.
- **Independent verifier**, when the Project weight table in the docs-conventions skill calls for one: start a subagent with a fresh context window. Give it the release record and the name of the environment variable that holds the access secret, and nothing else of this conversation; never the secret itself. It checks that the artifact identity matches the commit (deployment built from that SHA; tarball sha256 matches the file), runs the smoke suite itself, and reports pass or fail with evidence. It does not see your results first.

Record what was tested, where, and the results. Skipped checks and known limitations are written as such; they never count as coverage.

A **high** finding holds the release. A **medium** or **low** finding becomes an issue and is listed under known issues in the release notes and the record; it does not hold the release unless the owner says so at sign-off.

## 4. Sign-off

Present to the owner, in one message: version, candidate SHA, artifact identity, what was tested by you and by the verifier, open findings, and the exact publishing steps you will take. Ask for an explicit go for this version. Ordinary code review approval is not a go.

## 5. Publish

Only after the go, and only the exact staged artifact:

- **Site**: promote the staged deployment to production (see `references/vercel.md`). Do not redeploy.
- **Package**: publish the packed file (`npm publish <tarball>`; for crates, `cargo publish` from the same commit with the same lockfile, after checking `cargo package` reproduces the recorded sha256).
- **Tag** the candidate commit `vX.Y.Z` and create the GitHub release with the `CHANGELOG.md` section as its notes (in English if the changelog is in another language: translate the section for the release page).

## 6. Verify publication

- The production URL serves the promoted deployment's ID; the registry shows the version with the recorded checksum; the tag points at the candidate SHA.
- Record what is live, and anything missing, in the release record and on the version pull request.

## Rollback

A bad release is rolled back by promoting the previous known-good artifact (`vercel rollback`, or `npm deprecate` plus a fixed patch release), never by editing what was published. The fix goes through the main flow and a new version.

## Emergency

If something must ship before every check can run, the owner decides, and the release record states what was skipped, why it could not wait, and the follow-up that checks it after the fact.

## Release record

```markdown
## Release vX.Y.Z

- Candidate: <full SHA> (CI: <run URL>)
- Previous: vA.B.C
- Artifact: <deployment ID and URL | tarball name and sha256>
- Pull requests: #a, #b, #c
- Tested by the releaser: <what, where, result>
- Tested by the verifier: <what, where, result, or "not required by weight">
- Known issues: <#issue, one line each>
- Not tested / limitations: <list>
- Owner go: <date and the owner's words>
- Published: <production URL / registry URL / tag / release URL>, verified <date>
```
