# Releasing a package

## npm

1. **Stage**: from a clean checkout of the candidate commit, `npm ci` (or the project's frozen install), build, then `npm pack`. Record the tarball name and its sha256 (`sha256sum <file>.tgz`). `npm pack --dry-run` first, and check the file list: no tests, fixtures, source maps or secrets that should not ship, and nothing missing.
2. **Test the tarball**: in a new empty project, `npm install /path/to/<file>.tgz` and run a script that uses the public interface (types included for TypeScript packages). This catches missing files and broken `exports` that the repo's own tests cannot see.
3. **Publish after the go**: `npm publish <file>.tgz`, which publishes exactly that file. Use provenance (`--provenance`) when publishing from CI. Two-factor prompts and tokens are the owner's: the agent never handles them.
4. **Verify**: `npm view <name>@<version> dist.shasum dist.integrity` and compare with the staged file; install it from the registry in a clean project once more.
5. **Rollback**: npm versions cannot be overwritten; unpublishing is restricted. Deprecate the bad version (`npm deprecate <name>@<version> "<reason>, use <fixed>"`) and release a fixed patch.

## Rust crates

1. **Stage**: from a clean checkout of the candidate commit with the committed `Cargo.lock`, `cargo package`. Record the `.crate` file's sha256 (in `target/package/`). Check `cargo package --list` for the file list.
2. **Test**: `cargo publish --dry-run`, and build a small consumer against the packaged crate (a path dependency on the unpacked `.crate`) that exercises the public API.
3. **Publish after the go**: `cargo publish` from the same commit. Re-run `cargo package` immediately before and confirm the sha256 matches the staged file; if it does not, stop: the inputs changed.
4. **Verify**: the version appears on crates.io with the expected checksum (`cargo search`, the crates.io API).
5. **Rollback**: `cargo yank --version <version>` stops new dependents from picking it; publish a fixed patch.

## Both

A version is never reused. A release that publishes both a package and a site pins one candidate commit for both and records both artifacts.
