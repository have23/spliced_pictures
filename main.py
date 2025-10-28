#!/usr/bin/env python3
"""
图片拼接程序主入口
将多张图片拼接到一起，以最接近正方形的方式展现
支持PNG和JPG输入，输出高质量JPG
"""

import argparse
import sys
import os
import glob
import re
from splicer_engine import splice_image_files


def natural_sort_key(s):
    """
    自然排序键函数，用于按数字顺序排序文件名
    """
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split(r'(\d+)', s)]


def scan_folder_images(folder_path):
    """
    扫描文件夹中的图片文件，按文件名自然排序
    
    Args:
        folder_path (str): 文件夹路径
        
    Returns:
        list: 排序后的图片文件路径列表
    """
    if not os.path.exists(folder_path):
        raise ValueError(f"文件夹不存在: {folder_path}")
    
    if not os.path.isdir(folder_path):
        raise ValueError(f"路径不是文件夹: {folder_path}")
    
    # 支持的图片格式
    supported_formats = ('*.png', '*.jpg', '*.jpeg')
    image_files = []
    
    # 扫描所有支持的图片格式
    for format_pattern in supported_formats:
        pattern = os.path.join(folder_path, format_pattern)
        image_files.extend(glob.glob(pattern))
    
    # 按文件名自然排序
    image_files.sort(key=lambda x: natural_sort_key(os.path.basename(x)))
    
    return image_files


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='图片拼接工具 - 将多张图片拼接到一起，以最接近正方形的方式展现',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python main.py image1.jpg image2.png image3.jpg output.jpg
  python main.py *.jpg collage.jpg
  python main.py --quality 90 image1.jpg image2.jpg result.jpg
  python main.py --folder in/ output.jpg
  python main.py -f in/ output.jpg

支持的输入格式: PNG, JPG
输出格式: 高质量JPG
        """
    )
    
    parser.add_argument(
        'images',
        nargs='*',
        help='输入图片文件路径 (支持PNG和JPG格式)'
    )
    
    parser.add_argument(
        'output',
        help='输出文件路径 (JPG格式)'
    )
    
    parser.add_argument(
        '--quality', '-q',
        type=int,
        default=95,
        choices=range(1, 101),
        metavar='1-100',
        help='JPG输出质量 (默认: 95)'
    )
    
    parser.add_argument(
        '--max-width',
        type=int,
        default=1600,
        help='最大输出宽度，适应PC显示 (默认: 1600)'
    )
    
    parser.add_argument(
        '--folder', '-f',
        help='扫描指定文件夹下的所有图片文件进行拼接 (与images参数互斥)'
    )
    
    args = parser.parse_args()
    
    # 验证参数互斥性
    if args.folder and len(args.images) > 0:
        print("错误: --folder 参数与 images 参数不能同时使用")
        sys.exit(1)
    
    if not args.folder and len(args.images) < 1:
        print("错误: 至少需要一张输入图片或指定文件夹")
        sys.exit(1)
    
    if not args.output.lower().endswith(('.jpg', '.jpeg')):
        print("警告: 输出文件建议使用.jpg或.jpeg扩展名")
    
    # 获取图片文件列表
    if args.folder:
        # 文件夹扫描模式
        try:
            image_files = scan_folder_images(args.folder)
            if not image_files:
                print(f"错误: 文件夹 {args.folder} 中没有找到支持的图片文件")
                sys.exit(1)
            print(f"扫描文件夹 {args.folder}，找到 {len(image_files)} 张图片")
            for i, img_file in enumerate(image_files, 1):
                print(f"  {i}. {os.path.basename(img_file)}")
        except Exception as e:
            print(f"错误: {str(e)}")
            sys.exit(1)
    else:
        # 文件列表模式
        image_files = args.images
        # 检查输入文件是否存在
        missing_files = []
        for image_path in image_files:
            if not os.path.exists(image_path):
                missing_files.append(image_path)
        
        if missing_files:
            print("错误: 以下文件不存在:")
            for file in missing_files:
                print(f"  {file}")
            sys.exit(1)
    
    try:
        print("开始图片拼接...")
        print(f"输入图片: {len(image_files)}张")
        print(f"输出文件: {args.output}")
        print(f"质量设置: {args.quality}")
        
        # 执行图片拼接
        result = splice_image_files(image_files, args.output, args.quality)
        
        print("\n拼接完成!")
        print(f"输出文件: {result['output_path']}")
        print(f"画布尺寸: {result['canvas_size'][0]}x{result['canvas_size'][1]}")
        print(f"布局: {result['layout']}")
        print(f"图片数量: {result['image_count']}")
        print(f"空白位置: {result['blank_cells']}")
        
    except Exception as e:
        print(f"错误: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
