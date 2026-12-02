# -*- coding: utf-8 -*-

COLUMNS = [
    "種類", "論文タイトル", "論文タイトル（英）", "言語", "キーワード", "キーワード（英）",
    "公開日", "ファイル名", "ファイル公開日", "ライセンス表記", "非会員価格", "学会員価格",
    "著者名", "著者名（英語）", "著者所属", "著者所属（英語）", "論文概要", "論文概要（英語）",
    "研究会名", "研究会名略称", "雑誌名", "雑誌名（英）", "巻", "号", "開始ページ", "終了ページ",
    "発行年月日", "著作権所在", "研究会開催場所", "ページ数", "論文ID", "コンテンツの種類",
]

rows = [
    {
        "種類": "研究会資料",
        "論文タイトル": "アパレルECにおけるパーソナルAIの利用意向と理想の関与度〜商品選びと購入判断に着目して〜",
        "公開日": "2026-12-03",
        "発行年月日": "2026-12-03",
        "ファイル名": "SIG-PAI-004-01.pdf",
        "ライセンス表記": "(一社)人工知能学会",
        "著者名": "PARK,SOYEON|新西,誠人|田中,友理",
        "著者名（英語）": "PARK,SOYEON|Shinnishi,Makoto|Tanaka,Yuri",
        "著者所属": "多摩大学経営情報学部事業構想学科|多摩大学　経営情報学部|多摩大学　経営情報学部",
        "研究会名": "パーソナルAI研究会",
        "著作権所在": "(一社)人工知能学会",
        "論文ID": "SIG-PAI-004-01",
    },
    {
        "種類": "研究会資料",
        "論文タイトル": "学習者がAIの弟子を育てる対話の設計―Copalにおける説明入力と概念状態の振り返り―",
        "論文タイトル（英）": "Designing Dialogues in Which Learners Nurture an AI Apprentice: Explanation Input and Reflection on Concept States in Copal",
        "公開日": "2026-12-03",
        "発行年月日": "2026-12-03",
        "ファイル名": "SIG-PAI-004-02.pdf",
        "ライセンス表記": "(一社)人工知能学会",
        "著者名": "笹埜,健斗",
        "著者名（英語）": "Sasano,Kento",
        "著者所属": "岡山大学",
        "著者所属（英語）": "Okayama University",
        "研究会名": "パーソナルAI研究会",
        "著作権所在": "(一社)人工知能学会",
        "論文ID": "SIG-PAI-004-02",
    },
    {
        "種類": "研究会資料",
        "論文タイトル": "既読スルーをめぐる認識の違いとWell-Beingを考える情報モラル教育の実践 ―Personaryを用いた多面的な視点の可視化―",
        "論文タイトル（英）": "Information Ethics Education for Well-Being amid Different Perceptions of Being Left on Read: Visualization of Multiple Perspectives with Personary",
        "公開日": "2026-12-03",
        "発行年月日": "2026-12-03",
        "ファイル名": "SIG-PAI-004-03.pdf",
        "ライセンス表記": "(一社)人工知能学会",
        "著者名": "加納,寛子",
        "著者名（英語）": "Kanoh,Hiroko",
        "著者所属": "山形大学",
        "著者所属（英語）": "Yamagata University, Institute of Arts and Sciences",
        "研究会名": "パーソナルAI研究会",
        "著作権所在": "(一社)人工知能学会",
        "論文ID": "SIG-PAI-004-03",
    },
]

# conf18/presenter_users_ai_22_205.csv（実際にAI書庫へ登録されたCSV）を解析して判明した、
# 内容が空でも必ずクォートする列（それ以外の列は空なら無クォートのまま）
ALWAYS_QUOTE = {
    "種類", "論文タイトル", "論文タイトル（英）", "ファイル名", "ライセンス表記",
    "著者名", "著者名（英語）", "著者所属", "著者所属（英語）",
    "論文概要", "論文概要（英語）", "研究会名", "著作権所在",
}

def fmt(col, v):
    if v:
        return f'"{v}"'
    return '""' if col in ALWAYS_QUOTE else ""

lines = []
lines.append(",".join(COLUMNS))
for row in rows:
    lines.append(",".join(fmt(c, row.get(c, "")) for c in COLUMNS))

out = "\r\n".join(lines) + "\r\n"
with open("SIG-PAI-004_aishoko.csv", "wb") as f:
    f.write(out.encode("cp932"))

print("書き出し完了: SIG-PAI-004_aishoko.csv")
