"""
布局计算器模块
负责计算图片拼接的最优行列布局
"""

import math


def calculate_layout(image_count):
    """
    计算最优的行列布局
    
    Args:
        image_count (int): 图片数量
        
    Returns:
        tuple: (rows, cols) 行数和列数
    """
    if image_count <= 0:
        return (0, 0)
    
    # 计算最接近正方形的行列数
    cols = math.ceil(math.sqrt(image_count))
    rows = math.ceil(image_count / cols)
    
    # 如果行列数差距太大，尝试调整以获得更接近正方形的布局
    if abs(rows - cols) > 1:
        # 尝试减少列数
        test_cols = cols - 1
        test_rows = math.ceil(image_count / test_cols)
        if abs(test_rows - test_cols) < abs(rows - cols):
            rows, cols = test_rows, test_cols
    
    return (rows, cols)


def get_layout_info(image_count):
    """
    获取完整的布局信息
    
    Args:
        image_count (int): 图片数量
        
    Returns:
        dict: 包含布局信息的字典
    """
    rows, cols = calculate_layout(image_count)
    total_cells = rows * cols
    blank_cells = total_cells - image_count
    
    return {
        'rows': rows,
        'cols': cols,
        'total_cells': total_cells,
        'blank_cells': blank_cells,
        'image_count': image_count
    }


if __name__ == "__main__":
    # 测试布局计算
    test_counts = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    for count in test_counts:
        info = get_layout_info(count)
        print(f"{count}张图片: {info['rows']}行{info['cols']}列, 空白位置: {info['blank_cells']}")
