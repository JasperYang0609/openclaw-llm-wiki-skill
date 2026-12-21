# 企業智庫範例：器材借用小組（team-demo）

這是一個虛構情境，用來展示如何填寫 [SCHEMA 範本](../templates/SCHEMA.md)。下方的來源與決策都是示範資料，不是已安裝的檔案或真實紀錄。請勿直接取代現有的 `SCHEMA.md`。

## Domain

小組借出投影機和轉接器。智庫記錄借還步驟、保養規則和變更原因，不收錄借用人名單、聯絡資料或帳號資訊。

- 成員查詢流程，管理者整理已核准的資料，負責人確認規則變更。
- 本機預設啟用 `decisions/`、`sops/`、`customers/`、`products/`、`contacts/`、`people/`、`concepts/`、`comparisons/`、`syntheses/`、`queries/` 和 `brand/`。目錄存在不代表必須填資料。
- 借還流程放 `sops/`；「為什麼新增歸還檢查」放 `decisions/`。其他分類有需要再預覽變更，不預先建立所有目錄。

## 範例來源與頁面

假設已獲准的本機來源 `inbox/return-note.md` 只寫著：「歸還投影機時要確認轉接器一併歸還，避免下一位借用者缺件。」原始紀錄保持不變。建立 `decisions/check-adapter.md` 時，填入九個必要欄位，另加 `single_source` 標記：

```markdown
---
title: 歸還投影機時核對轉接器
created: 2026-01-12
updated: 2026-01-12
type: decision
tags: [type-decision, product-projector]
sources: [inbox/return-note.md]
confidence: low
wikilinks_confidence: low
categories: [decisions]
single_source: true
---

歸還時核對轉接器，避免下一次借用時缺件。來源：[歸還紀錄](../inbox/return-note.md)。
```

只在獲准寫入時更新 `index.md` 和 `log.md`，並把本次變更提交到本機 Git。沒有第二份證據時，不提高信心等級，也不虛構連結。

## Tag taxonomy

### Strict-tier products

- `product-projector`
- `product-adapter`

### Strict-tier Layer-2 types

- `type-decision`
- `type-sop`
- `type-customer`
- `type-product`
- `type-contact`
- `type-person`
- `type-concept`
- `type-comparison`
- `type-synthesis`
- `type-query`
- `type-brand`

### Loose tier

例如 `quarterly`、`pending-review`。不得把姓名或聯絡資訊放進標籤。

## 查詢與驗收

- 問「歸還投影機時要核對哪個配件？」以「投影機」「歸還」在核准目錄做本機文字搜尋。回讀決策頁及來源後回答「轉接器」，附上相對來源路徑。
- 問「逾期罰款多少？」本例沒有可支持的來源，應回答「目前沒有紀錄」，不推測金額、不搜尋網路。
- 本機建庫使用 `--skip-lancedb`；不預設索引、跨庫、排程或通知。備份至另一個獲准的私人位置，保留原件並核對檔案及 Git 版本。
