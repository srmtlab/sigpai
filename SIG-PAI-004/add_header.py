# -*- coding: utf-8 -*-

import io
import os
from pypdf import PdfWriter, PdfReader
from reportlab.lib.colors import Color
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

font_path = '/usr/share/fonts/truetype/fonts-japanese-mincho.ttf'
pdfmetrics.registerFont(TTFont('Yu Mincho Regular', font_path))
font_name = 'Yu Mincho Regular'

RIGHT_EDGE = 538  # sigcci/add_header.py の1行目(426,812)基準に合わせた右端

# (元ファイル名, 新ID)。発表順(現地→遠隔→遠隔)に合わせて01,02,03を割当。
files = [
    ("209-0460.pdf", "SIG-PAI-004-01"),  # PARK SOYEON他（多摩大学・現地）
    ("210-0127.pdf", "SIG-PAI-004-02"),  # 笹埜健斗（岡山大学・遠隔）
    ("210-0162.pdf", "SIG-PAI-004-03"),  # 加納寛子（山形大学・遠隔）
]

for filename, id in files:
    out_filename = id + ".pdf"
    print(f"処理中: {filename} -> {out_filename}")

    with open(filename, 'rb') as f:
        pdf = PdfReader(f)
        page = pdf.pages[0]

        packet = io.BytesIO()
        can = canvas.Canvas(packet, pagesize=A4)

        font_size = 8
        can.setFont(font_name, font_size)
        can.setFillColor(Color(0, 0, 0, alpha=1))
        can.drawRightString(RIGHT_EDGE, 812, "人工知能学会第二種研究会資料")
        can.drawRightString(RIGHT_EDGE, 803, "パーソナルAI研究会")
        can.drawRightString(RIGHT_EDGE, 794, id)

        can.save()

        packet.seek(0)
        header_pdf = PdfReader(packet)
        page.merge_page(header_pdf.pages[0])

        output = PdfWriter()
        output.add_page(page)
        for i in range(1, len(pdf.pages)):
            output.add_page(pdf.pages[i])

        with open(out_filename, "wb") as fout:
            output.write(fout)
            print(f"完了: {out_filename}")

print("すべてのファイルの処理が完了しました。")
