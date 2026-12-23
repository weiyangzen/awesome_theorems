# Pre-Refactor Archive Pointer (`Stage 5.1 / Stage 5.6`)

To reduce the `HEAD` working tree from `>240 MB` (`33,001` monolithic JSON/MD/instance files) to a clean, fast-browsing `< 25 MB` 3-layer mega-tree portal with every file `< 250 KB`, all legacy Stage 1–5.6 monolithic files remain **100% preserved and immutable** in Git history:

- **Immutable Git Tag**: [`archive/pre-refactor-stage5.1-5f70c78`](https://github.com/weiyangzen/awesome_theorems/tree/archive/pre-refactor-stage5.1-5f70c78) (`5f70c7842ca33e734c853d55c86c82b4b24028d6`)
- **Primary Private SSOT & Full Plane B / Legacy `.lean` Engine**: `zenkit-labs/ai4math` (retains all `14,865` ConjectureBench Plane B rows, `16` quarantined Physics rows, `458` migrated primary legacy `.lean` files, and complete `3,488`-file `.lean` SHA-256 inventory).
- **Clone Tip**: Use `git clone --depth 1 https://github.com/weiyangzen/awesome_theorems.git` for a lightweight `< 25 MB` working tree (note: a full unshallow clone downloads the `>544 MB` historical git pack containing pre-refactor snapshots).
