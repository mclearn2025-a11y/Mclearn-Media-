# McLearn Media deployment policy

## The rule that protects everything
In the main website repository, `.github/workflows/deploy-cloudflare.yml` publishes the live site on **every push to `main`**. So merging to `main` needs the same approval as a production release.

## Steps
1. **Branch.** Work on a branch and open a pull request. Never push straight to `main`.
2. **Test.** All automatic checks green. Complete `QA_CHECKLIST.md`.
3. **Check what becomes public.** Run `python3 -I tools/learning-hq/tests/check_public.py --stage` where it exists. Internal folders, including `standards`, `.agents`, `.claude` and `.gemini`, must be listed in `.assetsignore`.
4. **Preview.** Give Michael a preview link, or a screen recording if there is no preview.
5. **Write the undo plan.** Name the last good commit, and who will restore it and how.
6. **Get approval** naming this release. Approval of one release does not cover the next.
7. **Release** by merging.
8. **Check live.** Open the real site on a phone. Test the main task, sign-in and saving.
9. **Record** the date, commit, approver, checks and result.

## Undo
Cloudflare Pages: open the project, Deployments, choose the last good production deployment, and roll back. Then revert the change on a branch so the code matches the site. A rollback does **not** undo database changes, so back up the database first when a release touches it.

## Stop the release if
- a test fails or was skipped without a reason
- a secret shows up in the change
- the change touches a database and there is no backup
- it targets an unexpected Cloudflare project or account

## Secrets
Keep them in GitHub Actions secrets or Cloudflare secrets only. Give each token the least access it needs.

## Recommended GitHub settings for `main`
Require a pull request, require the status checks to pass, and block force pushes and deletion.
