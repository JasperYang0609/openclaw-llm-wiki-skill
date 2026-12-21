# 企業智庫｜OpenClaw LLM Wiki

把團隊的決策、流程和常見問答整理成可查來源的 Markdown 資料夾（vault）。每個團隊獨立使用一個 vault，資料和技能分開存放。

## 免改碼安裝（固定版本）

請在要使用的 OpenClaw 工作區操作，備妥支援 Git 技能安裝的 OpenClaw、Git（支援 `git init -b`）和 Python 3.9 以上版本。若已有同名技能，先停下，備份原版本與自訂內容，不要強制覆蓋。首次安裝請核對來源與版本，依提示審閱後再確認：

```sh
openclaw skills install git:JasperYang0609/openclaw-llm-wiki-skill@install-2026.12.21
openclaw skills info openclaw-llm-wiki
```

第二行應顯示 `openclaw-llm-wiki` 可用，且來源是剛安裝的工作區。這只證明 CLI 找得到技能，**尚未建立智庫**，也不代表執行中的助理已載入。找不到時先查工作區、版本和安裝訊息，不要改裝原始碼根目錄或強制重裝。固定版本不會自動跟隨主線。

### 把這段交給助理

> 請用 openclaw-llm-wiki 幫我建立最小本機企業智庫。先和我確認代號、用途、全新的私人資料夾及本機備份位置。若目標已存在、有連結或有舊資料，請停止，不覆蓋也不重新初始化。只建預設資料夾和本機 Git 初始版本，使用 `--skip-lancedb`。不匯入文件、不外傳、不建向量索引、不接雲端或排程。完成後請核對初始提交、工作樹與備份，回報結果，不要貼出資料內容。

例如代號 `team-demo`、用途「整理器材借用流程與保養決策」。代號限 1–40 個小寫英文字母、數字及分隔用的單一連字號。用途只寫簡短、非敏感的說明，不需要 API 金鑰。安裝會從 GitHub 下載技能；本機建庫不需把資料交給外部服務。使用遠端助理時，請勿把私人文件或內容貼入對話。

### 驗收與資料保護

- **建庫前**：確認已有可用且獲准的 Git 作者與提交者身分。工具的自動提交不簽章，會略過 Git 的 `pre-commit`、`commit-msg` 檢查；若政策不允許，請停止，不要降低安全設定。
- **建庫後**：預設 10 個核心分類加 `brand/`，另有 `inbox/`、`_meta/`、`SCHEMA.md`、`index.md`、`log.md` 等。確認本機 Git 有初始提交、沒有未提交變更或遠端。`index.md` 是文字目錄；`_meta/lancedb-config.yaml` 只記錄名稱，兩者都不代表已建立向量索引。
- **備份與復原**：在同意且不會同步到雲端的本機位置另存完整副本（含隱藏檔、`.git`、`_meta/` 和未追蹤檔），核對檔案及 Git 版本。Git 歷史不能取代備份。復原先在另一個空位置驗證，保留原件；升級技能不用重建 vault。
- **已存在或中途失敗**：保留現場，經同意先備份，再選新位置或另做復原評估。不要直接重跑 `init_vault.py`；即使沒加 `--overwrite`，它仍可能重寫 `_meta/` 設定或將既有工作納入提交。拒絕覆蓋是助理在呼叫腳本前執行的保護。

## 使用範圍

- 用本機文字搜尋已授權的資料，回讀來源再回答。範例：「器材歸還時要檢查什麼？請列出依據，找不到就說明。」空智庫不會自動取得團隊資料。
- 管理者可先預覽分類變更，並對授權範圍做健康檢查。13 項檢查中，跨頁連結與資料缺口兩項需助理判讀，Python 只會提示待處理。Discord 提及路由、通知與定期工作不隨技能安裝。
- [Discord 備份](https://github.com/JasperYang0609/openclaw-discord-server-backup)與[語意搜尋](https://github.com/JasperYang0609/openclaw-lancedb-knowledge-skill)是獨立選項。安裝本技能不授權匯入、跨庫查詢、外部模型處理、上傳、付費或索引。即使有本機向量庫，查詢仍可能外送；未另行核准就只用本機文字搜尋。

## 原始碼與維護

- [技能操作規則](openclaw-llm-wiki/SKILL.md) · [虛構團隊範例](openclaw-llm-wiki/references/example-team-schema.md) · [本機查詢驗收](openclaw-llm-wiki/references/local-archive-acceptance.md)
- [建庫腳本](openclaw-llm-wiki/scripts/init_vault.py) · [健康檢查](openclaw-llm-wiki/scripts/lint.py) · [分類變更預覽](openclaw-llm-wiki/scripts/migration_plan.py) · [版本紀錄](CHANGELOG.md)

原始碼庫的技能位於 `openclaw-llm-wiki/` 子目錄，安裝請用上方固定版本。維護者可在原始碼根目錄用已安裝的 `pytest` 和 `rg` 執行 `python3 -m pytest -q tests/`。測試只用合成資料；請勿把真實 vault、備份、設定、憑證或對話紀錄交給外部工具或提交至本庫。
