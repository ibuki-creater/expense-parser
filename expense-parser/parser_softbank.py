import json

import pymupdf

PDF_FILE = "wifi_202610.pdf"

# PDFを開く
doc = pymupdf.open(PDF_FILE)

# 全ページの文字を取得
text = ""

for page in doc:
    text += page.get_text()

# テキストを保存
with open("dump.txt", "w", encoding="utf-8") as f:
    f.write(text)

# JSON出力
result = {
    "file": PDF_FILE,
    "text": text,
}

print(json.dumps(result, ensure_ascii=False, indent=2))

print("\ndump.txt を出力しました")