# dev-skills

開発の作業手順を、1つの MCP サーバから配る。スキルはローカルの `~/.cursor/skills` や `.cursor/skills` へコピーしない。

本文は [Agent Skills](https://agentskills.io) の `SKILL.md`。配信は MCP の Skills 拡張 [`io.modelcontextprotocol/skills`](https://modelcontextprotocol.io/extensions/skills/overview)（SEP-2640）。`skills/list` と `skills/get` が名前、説明、関連理由、ファイルのダイジェストを返し、本文は `resources/read` で必要なものだけ読む。

Cursor はこの拡張をスキル一覧へ自動では載せない。同じカタログを `list_categories`、`list_skills`（`category` で絞り込み可）、`read_skill`、`read_skill_file` から読む。サーバの説明に、作業前にここから選んで本文に従うと書いてある。

## 使い方

```bash
python -m venv .venv
.venv/bin/pip install -e .
```

`.cursor/mcp.json` がこのサーバを指す。Cursor でこのフォルダを開き、MCP を再読み込みする。

```json
{
  "mcpServers": {
    "dev-skills": {
      "type": "stdio",
      "command": "${workspaceFolder}/.venv/bin/python",
      "args": ["-m", "dev_skills_mcp"],
      "env": {
        "PYTHONPATH": "${workspaceFolder}/src",
        "DEV_SKILLS_DENY_OFFENSIVE": "0"
      }
    }
  }
}
```

すべてのプロジェクトで使うときは、同じ内容を `~/.cursor/mcp.json` に足し、`command` と `PYTHONPATH` をこのリポジトリの絶対パスにする。足すサーバは `dev-skills` の1つ。

`DEV_SKILLS_DENY_OFFENSIVE` を `1` にすると、攻撃の実行、攻略、攻撃シミュレーションを手順にする `cybersecurity` のスキルを、一覧と本文の両方から外す。検出、調査、防御の実装、復旧の確認は残る。`security` の防御手順は対象にならない。`0` のときは全部配る。`true`、`yes`、`on` も `1` と同じ。

スキルファイルを変えたあとは MCP サーバを再起動する。カタログは起動時に読む。

## カタログ

スキルは `skills/<カテゴリー>/<サブカテゴリー>/<スキル名>/SKILL.md` に置く。このパスが URI になる（例: `skill://security/appsec/xss-prevention/SKILL.md`）。分類の名前と説明は [skills/categories.yaml](skills/categories.yaml)、全件の一覧は [CATALOG.md](CATALOG.md)。

| カテゴリー | サブカテゴリー |
| --- | --- |
| セキュリティ `security` | `appsec`, `identity`, `secrets-crypto`, `supply-chain`, `secops`, `audit` |
| WEB `web` | `frontend`, `design`, `inclusive`, `http` |
| 言語 `languages` | `application`, `systems`, `scripting` |
| データ `data` | `database`, `caching`, `privacy`, `time`, `money`, `ingest` |
| 品質 `quality` | `testing`, `debugging`, `ci` |
| 共同作業 `collaboration` | `git`, `review`, `community`, `superpowers`, `engineering`, `practice` |
| デリバリー `delivery` | `release`, `infrastructure`, `terraform`, `hosting`, `gcp` |
| 設計 `architecture` | `decisions`, `code` |
| 運用 `operations` | `monitoring`, `incident`, `runtime`, `recovery` |
| ドキュメント `documentation` | `writing` |
| 技術スタック `stack` | `typescript`, `react`, `react-native`, `styling`, `server`, `elixir`, `orm`, `auth`, `next`, `svelte`, `backend`, `agents` |
| サイバーセキュリティ運用 `cybersecurity` | 33 サブカテゴリー（`skills/categories.yaml`） |

ここで書いたスキルの関連理由は `SKILL.md` の `metadata.reason` / `metadata.reason_ja`。取り込みスキルでは `.dev-skills.yaml` にある。`metadata.relates_to` は次に読むスキルとその理由で、カテゴリーをまたいでつながる。

ここで書いたスキルは、公開されている開発の慣行（OWASP、NIST SP 800-63B、Conventional Commits、Semantic Versioning、WCAG、Core Web Vitals、OpenTelemetry など）に沿う。`security` は防御側の手順だけを扱う。

## 出典

取り込みスキルは上流のバイト列のまま置く。ここで書いたものは公式ドキュメントに基づく。

| 範囲 | 出典 | ライセンス |
| --- | --- | --- |
| TypeScript 6 件 | [microsoft/typescript-skills](https://github.com/microsoft/typescript-skills) `23092049` | MIT, Microsoft Corporation |
| Hono 3 件 | [honojs/skills](https://github.com/honojs/skills) `e54ce51f` | MIT, Yusuke Wada |
| `drizzle` | [drizzle-team/drizzle-orm](https://github.com/drizzle-team/drizzle-orm) `v1.0.0-rc.6` (`f163324d`) | MIT（package.json）と Apache-2.0（リポジトリ）。両方の文面を同梱 |
| Next.js 6 件 | [vercel/next.js](https://github.com/vercel/next.js) `14884b3c` | MIT, Vercel, Inc. |
| Svelte 2 件 | [sveltejs/ai-tools](https://github.com/sveltejs/ai-tools) `5c3ad9ba` | MIT, Svelte Contributors |
| `playwright-cli` | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) `dc5f4d56` | Apache-2.0, Microsoft Corporation |
| Prisma 6 件 | [prisma/skills](https://github.com/prisma/skills) `b4bebffd` | MIT, Prisma |
| Supabase 2 件 | [supabase/agent-skills](https://github.com/supabase/agent-skills) `c9be0e93` | MIT, Supabase |
| `webapp-testing`, `frontend-design`, `mcp-builder`, `claude-api`, `skill-creator` | [anthropics/skills](https://github.com/anthropics/skills) `e4bb5d96` | Apache-2.0, Anthropic, PBC |
| `better-auth`, `react-components`, `react-aria-components`, `tailwind-css` | このリポジトリ | MIT |
| Terraform 16 件と `aws-ami-builder` | [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) `5e30fa5c` | MPL-2.0, HashiCorp, Inc. |
| AWS 12 件 | [awslabs/agent-plugins](https://github.com/awslabs/agent-plugins) `a8eea0d0` | Apache-2.0, Amazon.com, Inc. or its affiliates |
| `use-railway` | [railwayapp/railway-skills](https://github.com/railwayapp/railway-skills) `29b37e47` | MIT, Railway Corporation |
| Vercel 9 件 | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) `5a37a632` | README が MIT。LICENSE が無いので Vercel, Inc. の MIT 文面を同梱 |
| Superpowers 15 件 | [obra/superpowers](https://github.com/obra/superpowers) `22f0b463` | MIT, Jesse Vincent |
| 開発ワークフロー 30 件 | [mattpocock/skills](https://github.com/mattpocock/skills) `255351f0` | MIT, Matt Pocock |
| 開発の実践 25 件 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) `e997ac5b` | MIT, Addy Osmani |
| `karpathy-guidelines` | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) `2c606141` | README と plugin.json が MIT。LICENSE が無いので forrestchang の MIT 文面を同梱 |
| Trail of Bits 97 件 | [trailofbits/skills](https://github.com/trailofbits/skills) `149d7b21` | CC-BY-SA-4.0, Trail of Bits |
| `gh`, `gh-skill` | [cli/cli](https://github.com/cli/cli) `aec38089` | MIT, GitHub Inc. |
| Google Cloud 196 件（`skills/cloud` 全体） | [google/skills](https://github.com/google/skills) `fd050d40` | Apache-2.0, Google LLC |
| サイバーセキュリティ 818 件 | [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) `54a79883` | Apache-2.0 |

`cybersecurity` はコミュニティの知識ベースで、Anthropic 公式ではない。攻撃側と防御側の両方と補助スクリプトがあり、上流の表記どおり許可を得た対象に限る。近いサブカテゴリーは1つにまとめ、各スキルは同じサブカテゴリーの隣を指す。LICENSE が無かった1件にはリポジトリの Apache-2.0 文面を足した。Google Cloud の各スキルにも、リポジトリの LICENSE を同梱した。

再配布できない、またはこのカタログの範囲外なので入れていないもの:

- [better-auth/skills](https://github.com/better-auth/skills) はライセンスが無い。React Aria の公式スキルは約 180 ファイルの生成物。Tailwind CSS と React には公式スキルが無い。この4つはここで書いた。
- AWS の SageMaker と HyperPod、Azure 向け Packer。
- `google/skills` の広告、アナリティクス、開発者向け製品、端末向けスキル。
- Matt Pocock の `skills/in-progress` は未公開の下書き。`code-review` はここの同名スキルと衝突する。Addy Osmani の `test-driven-development` は Superpowers の同名スキルと衝突する。Trail of Bits のテスト用フィクスチャは入れていない。
- Prisma の非推奨エイリアスと `prisma-compute`。`svelte-mcp-feedback`。
- Anthropic の文書作成・デザイン素材（`docx`, `pdf`, `pptx`, `xlsx`, テーマ、フォント）。`web-artifacts-builder` はバイナリの tar を同梱している。
- Stripe。配布元が Git リポジトリではなく、ライセンスを確認できるまで入れていない。

## 取り込みスキル

`SKILL.md` と補助ファイルは上流のバイト列のまま。`LICENSE` を同梱し、関連理由と出典は `.dev-skills.yaml` に書く。このファイルは MCP では配られず、`list_skills` の `source` と CATALOG.md に出る。

取り込みスキルには `Use when` と 160 行の制限を課さない。`typescript-report-issue` は上流で `disable-model-invocation: true` なので、ユーザーが名前で頼んだときだけ使う。

## 上流の更新

毎週月曜 09:00 JST、[`.github/workflows/update-skills.yml`](.github/workflows/update-skills.yml) が各 `.dev-skills.yaml` の `source.repository` を見る。記録した revision と違うときだけ本文を置き、`CATALOG.md` を作り直し、テストのあと pull request を開く。関連理由は残す。

Google Cloud の `skills/cloud` とサイバーセキュリティの `skills` は、スキルの追加と削除も追随する。それ以外は、今入っているパスだけを更新する。Drizzle はデフォルトブランチにスキルが無いので、スキルを含む最新のリリースタグを見る。

手動で同じ処理を走らせる:

```bash
PYTHONPATH=src .venv/bin/python scripts/sync_upstream.py
```

## スキルを足す

`skills/<カテゴリー>/<サブカテゴリー>/<name>/SKILL.md` を置く。分類は `categories.yaml` に定義済みのものを使う。新しい分類が要るなら先にそこへ足す。

- `name` はフォルダ名と一致させ、カタログ全体で一意にする。
- `description` には何をするかと、いつ使うか（`Use when`）を書く。
- `metadata` には慣行の名前、`reason`、`reason_ja`、1つ以上の `relates_to` が要る。

関連先が実在しない、未定義の分類に置いた、スキルのないサブカテゴリーがある、取り込みスキルに `LICENSE` や `source` がない、のいずれかでサーバは起動しない。

```bash
PYTHONPATH=src .venv/bin/python -m dev_skills_mcp --catalog > CATALOG.md
PYTHONPATH=src .venv/bin/python -m pytest
```
