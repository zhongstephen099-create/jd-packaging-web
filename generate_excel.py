import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import ColorScaleRule
import os

# Create workbook and sheet
wb = Workbook()
# Set default font
wb._named_styles['Normal'].font = Font(name='Microsoft YaHei', size=11)
ws = wb.active
ws.title = "作品台账"

# 1. Header and Sample Data
headers = [
    "作品编号", "作品大类", "作品名称", "作者姓名", "年级/班级", "指导老师", "收稿时间", "投稿状态", 
    "评委1打分", "评委2打分", "评委3打分", "平均分", "最终得分", "评审评语", "获奖等级", "展区位置", "归档状态", "备注"
]

data = [
    ["1-01", "硬笔书法", "《廉洁赋》", "张三", "高一（3）班", "李老师", "2026-06-01", "已收", 92, 95, 93, "=AVERAGE(I2:K2)", "=TRIMMEAN(I2:K2,2/3)", "字体工整，主题贴合", "一等奖", "1区-书法展区", "已归档", ""],
    ["1-02", "硬笔书法", "《清风颂》", "李四", "初二（1）班", "王老师", "2026-06-02", "已收", 88, 90, 89, "=AVERAGE(I3:K3)", "=TRIMMEAN(I3:K3,2/3)", "结构清晰，内容完整", "二等奖", "1区-书法展区", "已归档", ""],
    ["2-01", "软笔书法", "《廉洁自律》", "王五", "高三（2）班", "张老师", "2026-06-03", "已收", 94, 96, 95, "=AVERAGE(I4:K4)", "=TRIMMEAN(I4:K4,2/3)", "笔力遒劲，主题突出", "一等奖", "1区-书法展区", "已归档", ""]
]

# Write headers
for col_num, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col_num, value=header)
    # Header Style: Light blue background, white bold text, centered
    cell.fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
    cell.font = Font(name='Microsoft YaHei', color="FFFFFF", bold=True)
    cell.alignment = Alignment(horizontal="center", vertical="center")

# Write data
for row_num, row_data in enumerate(data, 2):
    for col_num, value in enumerate(row_data, 1):
        cell = ws.cell(row=row_num, column=col_num, value=value)
        cell.alignment = Alignment(horizontal="center", vertical="center")

# 2. Dropdown Lists (Data Validation)
# 作品大类
categories = "硬笔书法,软笔书法,国画,水彩/素描绘画,漫画插画,手抄报,剪纸手工,摄影作品,征文散文,诗歌词赋,短视频,文创设计"
dv_cat = DataValidation(type="list", formula1=f'"{categories}"', allow_blank=True)
ws.add_data_validation(dv_cat)
dv_cat.add("B2:B1000")

# 投稿状态
status = "已收,作废,重复投稿,不符合主题"
dv_status = DataValidation(type="list", formula1=f'"{status}"', allow_blank=True)
ws.add_data_validation(dv_status)
dv_status.add("H2:H1000")

# 获奖等级
awards = "一等奖,二等奖,三等奖,优秀奖,未获奖"
dv_awards = DataValidation(type="list", formula1=f'"{awards}"', allow_blank=True)
ws.add_data_validation(dv_awards)
dv_awards.add("O2:O1000")

# 3. Formatting
# Freeze first row
ws.freeze_panes = "A2"

# Date format for Column G
for row in ws.iter_rows(min_row=2, max_row=1000, min_col=7, max_col=7):
    for cell in row:
        cell.number_format = 'yyyy-mm-dd'

# Number format (2 decimal places) for columns I-M (9-13)
for col_idx in range(9, 14):
    for row in range(2, 1001):
        ws.cell(row=row, column=col_idx).number_format = '0.00'

# Conditional Formatting for Column M (最终得分)
color_scale_rule = ColorScaleRule(
    start_type='min', start_color='F8696B', # Red (Low)
    mid_type='percentile', mid_value=50, mid_color='FFEB84', # Yellow (Mid)
    end_type='max', end_color='63BE7B' # Green (High)
)
ws.conditional_formatting.add("M2:M1000", color_scale_rule)

# Auto-width
for column_cells in ws.columns:
    max_length = 0
    column = column_cells[0].column_letter
    for cell in column_cells:
        try:
            if len(str(cell.value)) > max_length:
                max_length = len(str(cell.value))
        except:
            pass
    adjusted_width = (max_length + 2) * 1.5 # Basic heuristic for CJK
    ws.column_dimensions[column].width = adjusted_width

# Filter
ws.auto_filter.ref = ws.dimensions

# Save
output_path = "校园廉洁文化大赛作品台账.xlsx"
wb.save(output_path)
print(f"Success: {output_path}")
