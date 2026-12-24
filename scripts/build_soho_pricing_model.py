"""Build the SOHO keychain pricing and public-benchmark workbook (Chinese)."""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(r"C:\Users\young\Downloads\keychain_site")
OUT = ROOT / "SOHO_EXPORT_PRICING_MODEL_CN.xlsx"

INK = "15463B"
PAPER = "F4F0E6"
YELLOW = "FFF1BD"
GREEN = "DDEBDD"
GREY = "EEF0EA"
THIN = Side(style="thin", color="C9D0C7")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(vertical="top", wrap_text=True)
HEADER_FILL = PatternFill("solid", fgColor=INK)


def title(ws, text, span):
    ws["A1"] = text
    ws["A1"].font = Font(size=18, bold=True, color=INK)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=span)
    ws.row_dimensions[1].height = 28


def header(ws, row, labels):
    for i, label in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=label)
        c.fill = HEADER_FILL
        c.font = Font(color="FFFFFF", bold=True)
        c.alignment = WRAP
        c.border = BORDER
    ws.freeze_panes = f"A{row + 1}"


def widths(ws, values):
    for i, col_width in enumerate(values, 1):
        ws.column_dimensions[get_column_letter(i)].width = col_width


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "先看这里"
    ws.sheet_view.showGridLines = False
    title(ws, "SOHO 金属礼品：报价与利润测算（中文）", 3)
    lines = [
        "用途：把‘成本×倍数’变成可执行的报价，并看清渠道费、售后、运营预留以后还剩多少。",
        "",
        "怎么用：",
        "1. 到「报价计算」只改黄色格子；绿色是公式自动结果。",
        "2. 先拿供应商的正式报价和货代报价；没有正式报价前，所有数字都只是示例。",
        "3. 「倍率速查」看不同倍数对应的毛利率；「公开价格锚」是市场参考，不是你的成本。",
        "",
        "三个概念别混：",
        "· 成本加成倍率（markup）= 报价 ÷ 到岸成本。×2 代表 100% 加成。",
        "· 毛利率（gross margin）=（报价 − 到岸成本）÷ 报价。×2 时毛利为 50%，不是把利润翻一倍。",
        "· 净贡献率 = 扣掉收款/平台/汇损、售后、运营/获客/人工预留后的贡献 ÷ 报价；不是会计净利润，未含所得税等。",
        "",
        "本表不把出口退税当作收益：未确认退税资格前，把「可退税额」填 0。",
        "默认参数全部是演示值（例如编号 2 块、1,000 件、运费 400 元），不是供应商报价，也不是预测。",
        "",
        "先记住：如果只看工厂单价 2–3 元人民币就报价 4–6 元，通常会漏掉运费、模具、样品、收款、售后和你的时间。",
    ]
    for i, line in enumerate(lines, 3):
        ws.cell(i, 1, line).alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("A3:C3")
    widths(ws, [120, 22, 22])

    wc = wb.create_sheet("报价计算")
    wc.sheet_view.showGridLines = False
    title(wc, "单款报价计算（人民币）", 3)
    wc["A3"] = "输入（黄色）"
    wc["A3"].font = Font(bold=True, color=INK)
    wc["A4"], wc["B4"], wc["C4"] = "项目", "数值", "说明"
    header(wc, 4, ["项目", "数值", "说明"])

    inputs = [
        (5, "采购单价（含税，¥/件）", 2.00, "供应商正式报价；统一按含税价填写。", "0.00"),
        (6, "可退税额（¥/件，未确认填 0）", 0.00, "只有确认可退的进项税才填；不确定就填 0。", "0.00"),
        (7, "单件包装 / 加工（¥/件）", 0.20, "背卡、袋子、盒子、印字等；注意可能另收版费。", "0.00"),
        (8, "开模 / 版费（¥/单）", 120.00, "一次性；如果供应商已把它摊进入单价，这里填 0。", "0.00"),
        (9, "打样费（¥/单）", 80.00, "打样费 + 打样运费；可退的请只填不可退部分。", "0.00"),
        (10, "国内运输 / 报关 / 货代（¥/单）", 100.00, "拖车、报关、单证、验货等人民币费用。", "0.00"),
        (11, "国际运费 + 保险（¥/单）", 400.00, "按实际货代报价；空运、海运、快递差别很大。", "0.00"),
        (12, "目的国关税 / 清关 / 尾程（¥/单）", 0.00, "只有你承担 DDP 时才填。若买方清关，填 0 并在报价注明。", "0.00"),
        (13, "其他固定费用（¥/单）", 0.00, "例如额外检测、仓储、银行电汇费。", "0.00"),
        (14, "数量（件）", 1000, "本次订单/本次报价对应的数量。", "0"),
        (15, "收款 / 平台 / 汇损（占报价 %）", 0.05, "例如 3%–6%；按实际渠道填。", "0.0%"),
        (16, "售后 / 重寄准备（占报价 %）", 0.03, "建议先留；新供应商可以留高一些。", "0.0%"),
        (17, "运营 / 获客 / 人工预留（占报价 %）", 0.15, "网站、广告、销售、打样沟通、你的时间、代账等。", "0.0%"),
        (18, "目标成本加成倍率（x）", 2.0, "报价覆盖预留后，净贡献要达到到岸成本的几倍。2 = 100% 加成。", "0.00"),
        (19, "参考汇率（¥ / USD）", 7.10, "报价当天用实际汇率替换。", "0.00"),
    ]
    for row, label, value, note, fmt in inputs:
        wc.cell(row, 1, label).alignment = WRAP
        c = wc.cell(row, 2, value)
        c.number_format = fmt
        c.fill = PatternFill("solid", fgColor=YELLOW)
        c.border = BORDER
        wc.cell(row, 3, note).alignment = WRAP
        wc.cell(row, 3).font = Font(size=10, color="555555")
        wc.cell(row, 1).border = BORDER
        wc.cell(row, 3).border = BORDER
    wc["A21"] = "输出（绿色）"
    wc["A21"].font = Font(bold=True, color=INK)
    header(wc, 22, ["项目", "数值", "说明"])
    outputs = [
        (23, "到岸总成本（¥/单）", "=B5*B14-B6*B14+B7*B14+B8+B9+B10+B11+B12+B13", "公式：(采购−可退)×数量 + 单件包装×数量 + 固定费用合计。", "0.00"),
        (24, "到岸单件成本（¥/件）", "=B23/B14", "所有本次订单成本摊到单件；不含你的利润和下面的百分比预留。", "0.00"),
        (25, "按倍率的裸报价（¥/件）", "=B24*B18", "到岸成本 × 目标倍率；尚未覆盖下面的百分比预留。", "0.00"),
        (26, "建议对外报价（¥/件）", "=ROUND(B25/(1-B15-B16-B17),2)", "覆盖收款、售后、运营预留后的价格；这是本表的主报价。", "0.00"),
        (27, "建议对外报价（USD/件）", "=ROUND(B26/B19,2)", "仅供展示/沟通；实际币种和汇率以报价为准。", "0.00"),
        (28, "建议报价合计（¥/单）", "=ROUND(B26*B14,2)", "数量 × 单件建议报价。", "0.00"),
        (29, "扣除预留后的净贡献（¥/件）", "=ROUND(B26*(1-B15-B16-B17)-B24,2)", "公式：报价 ×(1−收款−售后−运营) − 到岸成本。", "0.00"),
        (30, "净贡献率（占报价）", "=B29/B26", "这不是会计净利润；未扣所得税等。", "0.0%"),
        (31, "若只报「成本×2」的净贡献（¥/件）", "=ROUND(B24*2*(1-B15-B16-B17)-B24,2)", "演示：只按成本翻倍、但没有为渠道/售后/运营另加价时的结果。", "0.00"),
        (32, "若只报「成本×2」的净贡献率", "=B31/(B24*2)", "可正可负；负值表示这个价不够覆盖全部预留。", "0.0%"),
        (33, "覆盖所有预留的盈亏平衡报价（¥/件）", "=ROUND(B24/(1-B15-B16-B17),2)", "低于这个价格，连到岸成本 + 全部百分比预留都覆盖不了。", "0.00"),
    ]
    for row, label, formula, note, fmt in outputs:
        wc.cell(row, 1, label).border = BORDER
        wc.cell(row, 1).alignment = WRAP
        c = wc.cell(row, 2, formula)
        c.number_format = fmt
        c.fill = PatternFill("solid", fgColor=GREEN)
        c.border = BORDER
        wc.cell(row, 3, note).alignment = WRAP
        wc.cell(row, 3).font = Font(size=10, color="555555")
        wc.cell(row, 3).border = BORDER
    widths(wc, [38, 19, 78])
    wc.row_dimensions[4].height = 26

    wr = wb.create_sheet("倍率速查")
    title(wr, "成本加成倍率 ⇄ 毛利率（别把两者混了）", 5)
    header(wr, 3, ["成本加成倍率 x", "对应毛利率（未计预留）", "直接按倍率报价（¥/1元成本）", "覆盖B15+B16+B17后的报价（¥/1元成本）", "说明"])
    for i, x in enumerate([1.3, 1.5, 1.8, 2.0, 2.5, 3.0, 4.0, 5.0], 4):
        wr.cell(i, 1, x).number_format = "0.00"
        wr.cell(i, 2, f"=1-1/A{i}").number_format = "0.0%"
        wr.cell(i, 3, x).number_format = "0.00"
        wr.cell(i, 4, f"=ROUND(A{i}/('报价计算'!B15+'报价计算'!B16+'报价计算'!B17+1)*(-1)+A{i}/(1-('报价计算'!B15+'报价计算'!B16+'报价计算'!B17)),2)")
        wr.cell(i, 5, "x=2 时毛利=50%；倍率再高并不等于利润同样倍数。")
    for row in wr.iter_rows(min_row=4, max_row=11, min_col=1, max_col=5):
        for cell in row:
            cell.border = BORDER
            cell.alignment = WRAP
    widths(wr, [20, 25, 26, 33, 52])

    # Fix the long formula above with a clear, auditable one.
    for i in range(4, 12):
        wr.cell(i, 4, f"=ROUND(A{i}/(1-('报价计算'!B15+'报价计算'!B16+'报价计算'!B17)),2)").number_format = "0.00"

    wr["A14"] = "读法：毛利率 50% 不是‘赚一半的采购价’，而是售价的一半是毛利；从毛利里还要支付渠道费、售后、运营和你的时间。"
    wr.merge_cells("A14:E14")
    wr["A14"].alignment = WRAP
    wr["A14"].font = Font(color=INK, bold=True)

    wp = wb.create_sheet("公开价格锚")
    title(wp, "公开价格锚（只用于校准方向，不是你的报价）", 6)
    header(wp, 3, ["来源 / 日期", "产品与条件", "价格", "口径 / 注意", "链接"])
    anchors = [
        ("本项目的 1688 保存数据，2026-12-24 汇总", "99 款源商品页面标价（最高档）", "中位 ¥3.00；钥匙扣中位 ¥2.76；最高 ¥8.00", "小量页面标价；不是供应商正式报价，不含 logo/包装/运保/税。", ""),
        ("LeelinePromotion，2026-11-13", "锌合金钥匙扣，500–1,000 件，FOB 中国", "$0.20–$0.80 / 件", "单面装饰、标准split ring、polybag；供方列的行业基准，非统计样本。", "https://www.leelinepromotion.com/custom-keychain-cost/"),
        ("LeelinePromotion，2026-11-13", "40mm 锌合金、软珐琅、单面；1,000 件含模具", "$0.54 / 件（FOB 基准）", "同页示例：$0.42 FOB + $0.12/件模具费；还另计运费、关税等。", "https://www.leelinepromotion.com/custom-keychain-cost/"),
        ("LeelinePromotion，2026-11-13", "1,000 件锌合金到美国洛杉矶（假设 25% 关税）", "$1.37 / 件到岸", "含其例中模具、背卡、海运、清关、银行/验货等；关税假设已过时，只作成本结构参考。", "https://www.leelinepromotion.com/custom-keychain-cost/"),
        ("Quality Logo Products（美国促销品分销商）", "Custom keychains 全品类", "平均 $2.85；低至 $0.39", "页面 FAQ/价格范围的搜索摘要；具体产品随数量变化。", "https://www.qualitylogoproducts.com/personalized-keychains.htm"),
        ("DML Creation", "Soft PVC 钥匙扣 4C，100 / 300 / 500 / 1,000 件", "$7.78 / $2.76 / $2.13 / $1.75 每件", "小批量到批量；PVC，不是金属；可能另收版费/运费。", "https://dmlcreation.com/Product/soft-pvc-key-chain.htm"),
        ("Amber Promos，Elda 金属钥匙圈", "150 / 250 / 500 / 1,000 件", "$3.28 / $3.23 / $3.19 / $3.15 每件", "促销目录；激光雕刻设置费和其他费用另计；属于渠道零售价，不是 FOB。", "https://www.amberpromos.com/elda-keyring-nickel-finish-gunmetal-home-auto-keychains-keylights-134445"),
        ("Amazon 美国站，2026-12-24 检索", "个别 DTC 照片/文字定制钥匙扣", "$7.99–$18.99", "消费者零售价；含平台、履约、营销等，不能直接和 B2B 离岸价比较。", "https://us.amazon.com/dp/B0BG3WSFKM"),
        ("PPAI，Randy Conley，2025-04-21", "美国促销品分销商的毛利水平", "平均毛利 34%–36%；部分分销商 40%–45%", "行业从业者给出的分销商毛利；不等于你的净利，也不是定制工厂的利润。", "https://www.ppai.org/media-hub/randy-conley-how-to-grow-your-margins/"),
    ]
    for r, (source, product, price, note, url) in enumerate(anchors, 4):
        wp.cell(r, 1, source)
        wp.cell(r, 2, product)
        wp.cell(r, 3, price)
        wp.cell(r, 4, note)
        if url:
            c = wp.cell(r, 5, url)
            c.hyperlink = url
            c.style = "Hyperlink"
        for col in range(1, 6):
            wp.cell(r, col).border = BORDER
            wp.cell(r, col).alignment = WRAP
    widths(wp, [36, 47, 36, 66, 46])
    wp.freeze_panes = "A4"

    # Make the notes on the calculator slightly more visible.
    for row in range(5, 34):
        wc.row_dimensions[row].height = 28
    wc.freeze_panes = "A5"
    wb.calculation.fullCalcOnLoad = True
    wb.calculation.forceFullCalc = True
    wb.save(OUT)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
