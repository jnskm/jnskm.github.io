---
task: site-fixes
chunk: 35 disable-old-setup-script
version: V01
description: Disable setup_local_compression.sh in the old jnskm.com folder; it replaced the whole .env file.
status: done
created: 2026-12-24 09:49:57
started: 2026-12-24 09:49:57
finished: 2026-12-24 09:49:57
produced_by: {session: 44bd8422-5731-4d28-b585-b02ba0981077, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs:
  - {file: /Users/jnskm/Documents/Code/jnskm.com/scripts/setup_local_compression.sh, sha256: e48d46b5c2fbef340b45e6d701393be7deee128757c8d28512d60c67cf079a0b, commit: untracked in that repository}
method: Two lines added after the first line. Owner decision 2026-12-24, answer 1 ("Yes.").
verification: Run in an empty test folder with an .env file; exit code 1 and .env unchanged. The reverse patch restores the original bytes.
limits: Nothing was committed in the jnskm.com repository. The copy in this repository keeps the other .env lines and was not changed.
supersedes: none
---
Restore: in jnskm.com, apply the patch below with `patch -R -p1`.

```diff
--- a/scripts/setup_local_compression.sh
+++ b/scripts/setup_local_compression.sh
@@ -1,4 +1,6 @@
 #!/bin/bash
+echo "Disabled: this old copy replaces the whole .env file. Use scripts/setup_local_compression.sh in jnskm.github.io." >&2
+exit 1
 # Setup script for automatic local image compression
 # Run this once to set up automatic compression
 
```
