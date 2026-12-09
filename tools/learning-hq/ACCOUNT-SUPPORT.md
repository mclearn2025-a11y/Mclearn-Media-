# Account support runbook

Accounts are optional, free and have no email address. Learners' progress also stays on their own device.

**Forgot password, has a recovery code.** Account > Sign in > "Forgot your password? Use a recovery code". Enter the username, one code and a new password. The code is used up, other devices are signed out, and the learner keeps all synced progress. They can make a fresh set of 8 codes on the Account page (needs the current password); a new set cancels the old one.

**Forgot password, no codes left.** Nobody can reset it: McLearn Media cannot verify who owns an account without email, so we do not reset passwords by request. The learner makes a new account and restores a backup file (Settings > Restore from a backup). If their device still has their progress, signing in to the new account uploads it.

**Delete an account.** Account > Delete my account. This removes the user, sessions, recovery codes, age flag, synced data, completion records, portfolio, group memberships and posts, written work, and any groups or schools the account owns. Test after any change to the API: create an account, sync, claim a record, delete, then check that sign-in fails and the record link answers "No completion record has this number".

**Under-13 accounts.** Chosen at sign-up. The cloud tutor, public portfolio and teacher role stay off. A parent or teacher can delete the account at any time.

**Backups.** Settings > Download backup file. The file is plain JSON on the learner's device: not encrypted, so keep it private. It never contains the sign-in token.
