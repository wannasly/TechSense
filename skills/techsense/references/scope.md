# Scope check

Use a private, fresh baseline file outside the repository. Run from the same root with an existing HEAD and a quiet working tree. Fingerprinting reads all visible dirty files, including large untracked files. Skip for huge trees or sensitive artifacts. State stores paths, digests and symlink targets. Keep it local.

    python SKILL/scripts/scope.py save ../task-73.json
    python SKILL/scripts/scope.py check ../task-73.json --file src/a.py --dir tests/unit

Exit 0 means the observed paths fit the allowlist. With no flags any change is unexpected. Exit 2 means an unexpected path or invalid arguments. Exit 3 means no usable comparison. Inspect both old and new names for moves. Review preexisting edits manually even when the file is allowed. A shared file can contain work from multiple authors. Preserve it.

The result covers Git-visible final state, including staged edits. It cannot attribute ownership, detect transient edits, check ignored files or validate behavior. A changed HEAD or dirty submodule needs separate review. For a new repository inspect manually. Remove the private state file when the task ends.
