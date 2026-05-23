import random
import os
try:
    from openpyxl import Workbook
except ImportError:
    print("需要安装openpyxl库")
    exit(1)

def generate_knapsack_items(n=1000):
    items = []
    for i in range(1, n+1):
        weight = round(random.uniform(1, 100), 2)
        value = round(random.uniform(100, 1000), 2)
        items.append({
            '编号': i,
            '重量': weight,
            '价值': value
        })
    return items

def save_to_excel(items, filepath):
    wb = Workbook()
    ws = wb.active
    ws.title = "背包物品数据"
    
    ws['A1'] = '物品编号'
    ws['B1'] = '物品重量'
    ws['C1'] = '物品价值'
    
    for i, item in enumerate(items, start=2):
        ws[f'A{i}'] = item['编号']
        ws[f'B{i}'] = item['重量']
        ws[f'C{i}'] = item['价值']
    
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 12
    ws.column_dimensions['C'].width = 12
    
    for row in ws.iter_rows(min_row=1, max_row=1):
        for cell in row:
            cell.font = cell.font.copy(bold=True)
    
    wb.save(filepath)
    print(f"Excel文件已保存至: {filepath}")

def main():
    print("=" * 50)
    print("生成0-1背包问题1000个物品的数据")
    print("=" * 50)
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    data_dir = os.path.join(project_dir, "data")
    
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
    
    items = generate_knapsack_items(1000)
    
    excel_path = os.path.join(data_dir, "knapsack_items_1000.xlsx")
    save_to_excel(items, excel_path)
    
    print(f"\n已生成1000个物品的数据，保存至: {excel_path}")
    print("\n示例数据：")
    for i in range(5):
        print(f"物品 {items[i]['编号']}: 重量={items[i]['重量']}, 价值={items[i]['价值']}")

if __name__ == "__main__":
    main()