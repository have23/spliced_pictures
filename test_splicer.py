#!/usr/bin/env python3
"""
测试脚本 - 验证图片拼接功能
"""

import os
from PIL import Image
from splicer_engine import splice_image_files


def create_test_images():
    """创建测试图片"""
    test_dir = "test_images"
    os.makedirs(test_dir, exist_ok=True)
    
    # 创建不同颜色的测试图片
    colors = [
        (255, 0, 0),    # 红色
        (0, 255, 0),    # 绿色
        (0, 0, 255),    # 蓝色
        (255, 255, 0),  # 黄色
        (255, 0, 255),  # 紫色
        (0, 255, 255),  # 青色
    ]
    
    image_paths = []
    
    for i, color in enumerate(colors):
        # 创建图片
        img = Image.new('RGB', (200, 200), color)
        
        # 保存为JPG
        jpg_path = os.path.join(test_dir, f"test_{i+1}.jpg")
        img.save(jpg_path, 'JPEG', quality=95)
        image_paths.append(jpg_path)
        
        # 保存为PNG（测试格式转换）
        png_path = os.path.join(test_dir, f"test_{i+1}.png")
        img.save(png_path, 'PNG')
        image_paths.append(png_path)
    
    return image_paths


def test_different_counts():
    """测试不同图片数量的拼接"""
    test_dir = "test_images"
    output_dir = "test_output"
    os.makedirs(output_dir, exist_ok=True)
    
    # 获取所有测试图片
    all_images = [os.path.join(test_dir, f) for f in os.listdir(test_dir) if f.endswith(('.jpg', '.png'))]
    
    # 测试不同数量的图片
    test_counts = [1, 2, 3, 4, 5, 6]
    
    for count in test_counts:
        if count <= len(all_images):
            selected_images = all_images[:count]
            output_path = os.path.join(output_dir, f"collage_{count}_images.jpg")
            
            print(f"\n测试 {count} 张图片拼接...")
            try:
                result = splice_image_files(selected_images, output_path)
                print(f"✓ 成功: {result['output_path']}")
                print(f"  布局: {result['layout']}, 空白位置: {result['blank_cells']}")
            except Exception as e:
                print(f"✗ 失败: {str(e)}")


if __name__ == "__main__":
    print("开始测试图片拼接程序...")
    
    # 创建测试图片
    print("创建测试图片...")
    test_images = create_test_images()
    print(f"创建了 {len(test_images)} 张测试图片")
    
    # 测试不同数量的图片拼接
    print("\n测试不同数量的图片拼接...")
    test_different_counts()
    
    print("\n测试完成!")
