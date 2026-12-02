# Strip Repo Guide — study-code

Step 1（减法）的操作细节。变量 `$WORK_DIR` / `$STUDY_DIR` 的定义、路径回退阶梯，以及"只删拷贝，不删原件"的规则见 [SKILL.md](../SKILL.md) § Workspace & inputs 与 § Step 1 — strip-repo（减法）；本文件只承载剥离操作本身。

## 1. 源完整性预检（本地目标）

克隆前在 `$WORK_DIR` 运行 `git fsck --no-dangling`，确认 `refs` 与 index 可读。失败时不修原仓库——校验对象库一致后用 `cp -a "$WORK_DIR/." "$STUDY_DIR/stripped/"` 物化工作树，并把目标提交哈希（`git rev-parse HEAD`；读不到则记不可得）写入 `$STUDY_DIR/target-commit.txt`；此后溯源以该哈希为准，不以拷贝内 `.git` 为准。

## 2. 浅拷贝

远端用 `git clone --depth 1 <url> "$STUDY_DIR/stripped"`；本地用 `git clone --depth 1 "file://$WORK_DIR" "$STUDY_DIR/stripped"`（保留一份 `.git` 供追溯）。

## 3. 三类干扰项

在拷贝内删除以下三类干扰项：

- **工程类配置**：`package.json` 及 lockfile、`pyproject.toml`/`setup.*`、`tsconfig*.json`、`*.config.{js,ts,mjs,cjs}`、`Makefile`、`Dockerfile`、`docker-compose*`、CI 目录（`.github/`、`.gitlab-ci.yml` 等）、`.gitignore`/`.editorconfig`。
- **脚手架/生成物**：`dist/`、`build/`、`out/`、`generated/`、`vendor/`（纯第三方 vendor）、`node_modules/`、`__pycache__/`。
- **测试用例**：`tests/`、`test/`、`spec/`、`__tests__/`、`*.spec.*`、`*_test.*`、`test_*.py`、`fixtures/`。

## 4. strip-manifest

产出 `$STUDY_DIR/strip-manifest.md`：按类别的删除文件数，**并为每个被删的配置文件写一行用途**（如 `package.json — 声明运行时依赖与脚本入口`）。这份清单是 Step 4 技术栈判断的证据来源——删除的是噪音，不是事实。