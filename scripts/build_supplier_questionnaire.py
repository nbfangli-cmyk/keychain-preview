"""Create a send-ready Chinese supplier questionnaire and per-item confirmation sheet."""

from __future__ import annotations

import csv
import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

SITE = Path(r"C:\Users\young\Downloads\keychain_site")
OUT = SITE / "SUPPLIER_QUESTIONS_CN.xlsx"
README = SITE / "SUPPLIER_QUESTIONS_CN.md"

questions = [
    ("1", "P0", "合作与供给", "你们是工厂、贸易商还是工贸一体？实际生产在哪个城市/地区？", "请写明公司角色、工厂地址/主要产地。"),
    ("2", "P0", "合作与供给", "哪些工序你们自己做，哪些外发？外发环节怎么控制质量？", "请按工艺说明；哪一项由谁负责 QC。"),
    ("3", "P0", "产品范围", "我们发来的 99 款（含 SKU/颜色/形状选项）是否都在产、都能做？", "请逐款在“99款逐项确认”表中标：在产 / 停产 / 改款 / 无法做 / 需换 SKU；无法做的请给替代款。"),
    ("4", "P0", "材料与规格", "请确认每款的实际材质、尺寸、厚度、重量、表面处理、配件和可见的 SKU/选项；我们网站现有信息哪里需要改？", "逐款填写；若只能给范围，请写明范围及依据。对不确定项写“待确认”。"),
    ("5", "P0", "工艺能力", "可做哪些 logo/装饰工艺：激光、UV 打印、丝印、软/硬珐琅、滴胶、压铸/冲压、其他？各自适合什么材料和图稿？哪些外发？", "请列可做 / 不可做 / 外发；如有可能附样例或工艺说明。"),
    ("6", "P0", "定制范围", "能改哪些：尺寸、形状、表面、颜色、配件、刻字面？哪些必须开模？开模/版费多少？", "请注明“改款是否可行、一次性费用、是否影响 MOQ/交期”。"),
    ("7", "P0", "图片授权", "产品图片版权归谁？是否授权我们用于官网、广告和报价单？可否提供无水印、无中文、英文或更清晰的图？", "请给授权范围/期限；逐款提供可用图片或明确哪些不可用。"),
    ("8", "P1", "现货与补货", "哪些款有现货、哪些需生产？常备库存/补货周期多久？", "请按款标注。"),
    ("9", "P0", "MOQ", "起订量按款、按设计、按颜色还是按订单计算？不同设计/颜色能否合并凑量？是否接受打样单或小单？", "请举例说明；如不同材质/工艺有不同规则，请分别列出。"),
    ("10", "P0", "打样", "打样周期、费用、是否可抵扣大货？能用最终材料和工艺打样吗？可以保留确认样吗？", "请写明打样费、运费、时间、扣抵条件和确认样保存期限。"),
    ("11", "P0", "报价", "请按 3 个数量档（少量/中量/大量）报单价；报价包含/不包含什么？有效期多久？含税吗？币种？", "请给书面报价单；含开模费/样品费/版费/包装/运费/税费的独立行。"),
    ("12", "P0", "额外费用", "开模费、样品费、印刷版费、多色/双面/异形、单件包装、条码/标签、测试、加急费怎么收？", "请逐项列出收费方式和触发条件。"),
    ("13", "P0", "付款", "定金比例、尾款节点、支付方式、发票/合同形式？有无最低订单金额？", "请写明币种与可提供的票据。"),
    ("14", "P0", "交期", "确认图稿 / 样品 / 定金后，打样、大货、包装各需多少天？旺季或加急会怎样？怎么算延误？", "请分别给天数并说明起算点。"),
    ("15", "P0", "运输", "可做 EXW/FOB/DDP 哪些？到美国/英国/欧盟/加拿大/澳洲的参考时效和费用？谁负责清关、关税和税？可分地址发货吗？", "请写贸易术语、报价口径、目的地和地址限制。"),
    ("16", "P0", "包装", "有哪些包装形式（OPP袋/袋/背卡/盒等）？能否印刷、印名字、定制卡？价格、起订量和时间？能否提供包装实拍？", "按款式列出可选项；可否单件包装、独立发货。"),
    ("17", "P1", "条码与标签", "能否贴 SKU/条码/合规标签？能否按款分拣、贴外箱标？能一箱多款吗？", "请说明最低数量/费用/标签文件要求。"),
    ("18", "P0", "质检", "出货前检查哪些项目（外观、尺寸、重量、颜色、功能、配件、包装）？按什么标准？可否发验货照片/视频或接受第三方验货？", "请写清抽检或全检方式、不良判定、照片/视频安排。"),
    ("19", "P0", "次品处理", "常见缺陷有哪些？不良率参考是多少？出现错印、划痕、缺件、坏环时怎么补发或退款？谁承担费用、时限多久？", "请说明补发/退款/折扣规则和通知期限。"),
    ("20", "P0", "翻单一致性", "翻单能否与确认样/上次大货保持一致？模具和确认样保存多久？翻单是否还要再收开模费？", "请说明翻单 MOQ、颜色/表面差异范围。"),
    ("21", "P1", "运输防护", "建议怎样包装可以减少划痕、压坏、掉件？你们做过哪些跌落/运输测试或有怎样的包装经验？", "可附包装图、过往做法或测试说明。"),
    ("22", "P0", "合规资料", "有哪些材质证明或测试报告（REACH、CPSIA、Prop 65、镍释放等）？分别对应哪些款？有英文版吗？", "请提供文件名称、覆盖款号和有效期；没有的不要口头保证。"),
    ("23", "P1", "产品安全", "哪些款有小零件、磁铁、锐边或年龄限制？需要什么警示或标签？", "请按款列出；如没有资料写“待确认”。"),
    ("24", "P1", "环保/回收", "有再生、可回收或环保材料或证明吗？如果有，哪些说法可以用、哪些不能？", "请给证据及适用款；没有就写“不适用/无”。"),
    ("25", "P1", "品牌/白标", "可做中性包装、贴我们的品牌或白标吗？有无最低量、额外费用、是否独家？", "请说明 logo/商标使用范围和限制。"),
    ("26", "P1", "对接与变更", "我们的对接人是谁？时区、回复时间、进度更新和异常通知怎么做？调价/停产需提前多久通知？", "请填联系人（姓名/职务/邮箱/微信或其他方式）、回复时效和变更条款。"),
    ("27", "P1", "资料清单", "可提供哪些英文规格表、高清图、包装图、证书、样品或报价模板？", "请列可提供资料和获取方式。"),
]

CATEGORY_LABEL = {
    "keychains": "Keychain",
    "bookmarks": "Bookmark",
    "metal-cards": "Metal card",
    "coins": "Coin / token",
}

HEAD_FILL = PatternFill("solid", fgColor="15463B")
HEAD_FONT = Font(color="FFFFFF", bold=True)
P0_FILL = PatternFill("solid", fgColor="FCE3D9")
P1_FILL = PatternFill("solid", fgColor="EEF0EA")
THIN = Side(style="thin", color="C7CEC7")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(vertical="top", wrap_text=True)


def style_header(ws, ncols, row=1):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = HEAD_FILL
        cell.font = HEAD_FONT
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        cell.border = BORDER
    ws.freeze_panes = f"A{row + 1}"
    ws.auto_filter.ref = f"A{row}:{get_column_letter(ncols)}{ws.max_row}"


def widths(ws, vals):
    for i, w in enumerate(vals, 1):
        ws.column_dimensions[get_column_letter(i)].width = w


def main():
    products = json.loads((SITE / "src" / "data" / "products.json").read_text("utf-8"))

    wb = Workbook()
    ws = wb.active
    ws.title = "先看这里"
    ws.sheet_view.showGridLines = False
    ws["A1"] = "供应商问题表 + 99款确认模板"
    ws["A1"].font = Font(size=18, bold=True, color="15463B")
    ws["A3"] = "可以直接发的说明"
    ws["A3"].font = Font(bold=True)
    lines = [
        "你好，我们在整理官网的产品资料、报价口径和供应商信息，麻烦按下面两个表回复：",
        "1）《供应商问题表》：请先回 P0；不确定的写“待确认”，不适用写“不适用”。",
        "2）《99款逐项确认》：请逐行核对现有材质、尺寸、重量、选项/在产状态，填写右侧空白列。",
        "如果暂时没有资料，写“待确认”或“暂无”即可；有图片、证书、包装实拍、报价单请一起发。谢谢！",
        "",
        "填表规则：",
        "· 请保留编号，方便引用和复核。P0 = 第一轮优先；P1 = 第二轮补充。",
        "· 数量、价格、交期请带条件，例如“1000件、单面、普通袋、确认图稿后 15 天”。",
        "· 不能确定的不要猜，直接写“待确认”；不适用的写“不适用”。",
        "· 任何“可以做”的工艺/认证/回收材料，请同时说明哪些款适用、有没有文件或样品。",
        "",
        "用途：仅用于确认官网产品资料、后续报价和供应商能力，不用于零售定价对外承诺。",
        "整理日期：2026-12-24",
    ]
    for i, line in enumerate(lines, start=4):
        ws.cell(row=i, column=1, value=line).alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("A1:F1")
    widths(ws, [110, 16, 16, 16, 16, 16])

    wq = wb.create_sheet("供应商问题表")
    headers = ["编号", "优先级", "类别", "问题", "答复要求 / 请提供", "供应商回复"]
    wq.append(headers)
    for no, priority, cat, q, how in questions:
        wq.append([no, priority, cat, q, how, ""])
    for row in wq.iter_rows(min_row=2, max_row=wq.max_row):
        for cell in row:
            cell.border = BORDER
            cell.alignment = WRAP
        fill = P0_FILL if row[1].value == "P0" else P1_FILL
        row[1].fill = fill
    style_header(wq, len(headers))
    widths(wq, [6, 8, 15, 56, 46, 46])

    wi = wb.create_sheet("99款逐项确认")
    headers = [
        "序号", "Offer ID", "分类", "官网英文名", "站内页面",
        "现有材质", "现有表面/颜色说明", "现有定制说明", "现有包装说明", "参考尺寸/备注",
        "在产？（填写）", "实际材质/成分（填写）", "实际尺寸/重量（填写）",
        "可做工艺（填写）", "MOQ（填写）", "现有 SKU/选项是否正确？（填写）",
        "需要改的官网文案（填写）", "备注 / 附件（填写）",
    ]
    wi.append(headers)
    for i, p in enumerate(products, start=1):
        url = f"https://keychain-preview.pages.dev/{p['category']}/{p['slug']}/"
        wi.append([
            i, p["offer_id"], CATEGORY_LABEL.get(p["category"], p["category"]), p["title"], url,
            p.get("material", ""), p.get("finish", ""), p.get("customization", ""), p.get("packaging", ""),
            p.get("reference_note") or "", "", "", "", "", "", "", "", "",
        ])
        wi.cell(row=i + 1, column=5).hyperlink = url
        wi.cell(row=i + 1, column=5).style = "Hyperlink"
    for row in wi.iter_rows(min_row=2, max_row=wi.max_row):
        for cell in row:
            cell.border = BORDER
            cell.alignment = WRAP
    style_header(wi, len(headers))
    widths(wi, [6, 15, 14, 46, 65, 18, 30, 42, 28, 45, 18, 30, 25, 25, 15, 30, 45, 28])
    wi.row_dimensions[1].height = 38

    wb.save(OUT)

    # Plain-text version for pasting into an email or chat.
    lines = ["# 供应商问题表（可直接发）", "", "你好，我们在整理官网的产品资料和供应商信息，麻烦按下面问题回复。先回 **P0** 即可；不确定写“待确认”，不适用写“不适用”。逐款确认请用随附 Excel 的《99款逐项确认》表。谢谢！", "", "| 编号 | 优先级 | 类别 | 问题 | 请这样回复 / 附带 |", "|---|---|---|---|---|"]
    for no, priority, cat, q, how in questions:
        lines.append(f"| {no} | {priority} | {cat} | {q} | {how} |")
    lines += ["", "P0 = 第一轮优先；P1 = 第二轮补充。", "", "随附 Excel 包含：`先看这里`、`供应商问题表`、`99款逐项确认` 三个工作表。"]
    README.write_text("\n".join(lines) + "\n", "utf-8")
    print("wrote", OUT, README, "questions", len(questions), "products", len(products))


if __name__ == "__main__":
    main()
