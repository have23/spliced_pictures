"""
拼接引擎模块
负责将处理后的图片按照布局进行拼接
"""

from PIL import Image
from layout_calculator import get_layout_info


class SplicerEngine:
    """拼接引擎类"""
    
    def __init__(self, cell_width=400, cell_height=400):
        """
        初始化拼接引擎
        
        Args:
            cell_width (int): 每个单元格的宽度
            cell_height (int): 每个单元格的高度
        """
        self.cell_width = cell_width
        self.cell_height = cell_height
    
    def create_canvas(self, rows, cols):
        """
        创建拼接画布
        
        Args:
            rows (int): 行数
            cols (int): 列数
            
        Returns:
            PIL.Image: 空白画布
        """
        canvas_width = cols * self.cell_width
        canvas_height = rows * self.cell_height
        
        # 创建白色背景的画布
        canvas = Image.new('RGB', (canvas_width, canvas_height), (255, 255, 255))
        return canvas
    
    def splice_images(self, processed_images, output_path, quality=95):
        """
        拼接图片
        
        Args:
            processed_images (list): 处理后的图片列表
            output_path (str): 输出文件路径
            quality (int): JPG质量 (1-100)
            
        Returns:
            str: 输出文件路径
        """
        if not processed_images:
            raise ValueError("没有可拼接的图片")
        
        # 获取布局信息
        layout_info = get_layout_info(len(processed_images))
        rows = layout_info['rows']
        cols = layout_info['cols']
        
        print(f"布局信息: {rows}行{cols}列, 共{len(processed_images)}张图片")
        
        # 创建画布
        canvas = self.create_canvas(rows, cols)
        
        # 拼接图片
        image_index = 0
        for row in range(rows):
            for col in range(cols):
                # 计算当前位置
                x = col * self.cell_width
                y = row * self.cell_height
                
                if image_index < len(processed_images):
                    # 有图片，粘贴到对应位置
                    image = processed_images[image_index]
                    canvas.paste(image, (x, y))
                    image_index += 1
                else:
                    # 空白位置，已经是白色背景，不需要处理
                    pass
        
        # 保存拼接后的图片
        canvas.save(output_path, 'JPEG', quality=quality, optimize=True)
        
        # 获取输出图片信息
        output_info = {
            'output_path': output_path,
            'canvas_size': canvas.size,
            'layout': f"{rows}x{cols}",
            'image_count': len(processed_images),
            'blank_cells': layout_info['blank_cells']
        }
        
        return output_info
    
    def auto_adjust_cell_size(self, image_count, max_width=1600):
        """
        自动调整单元格尺寸以适应PC显示
        
        Args:
            image_count (int): 图片数量
            max_width (int): 最大宽度限制
            
        Returns:
            tuple: (cell_width, cell_height) 调整后的单元格尺寸
        """
        layout_info = get_layout_info(image_count)
        cols = layout_info['cols']
        
        # 计算合适的单元格宽度，确保总宽度不超过限制
        cell_width = min(600, max_width // cols)
        cell_height = cell_width  # 保持正方形单元格
        
        return cell_width, cell_height


def splice_image_files(image_paths, output_path, quality=95):
    """
    拼接图片文件的便捷函数
    
    Args:
        image_paths (list): 输入图片路径列表
        output_path (str): 输出文件路径
        quality (int): JPG质量
        
    Returns:
        dict: 拼接结果信息
    """
    from image_processor import ImageProcessor
    
    # 自动调整单元格尺寸
    engine = SplicerEngine()
    cell_width, cell_height = engine.auto_adjust_cell_size(len(image_paths))
    engine = SplicerEngine(cell_width, cell_height)
    
    # 处理所有图片
    processor = ImageProcessor(cell_width, cell_height)
    processed_images = []
    
    print("正在处理图片...")
    for i, image_path in enumerate(image_paths, 1):
        print(f"处理第 {i}/{len(image_paths)} 张图片: {image_path}")
        try:
            processed_image = processor.process_image(image_path)
            processed_images.append(processed_image)
        except Exception as e:
            print(f"警告: 无法处理图片 {image_path}: {str(e)}")
    
    if not processed_images:
        raise ValueError("没有成功处理的图片")
    
    # 拼接图片
    print("正在拼接图片...")
    result = engine.splice_images(processed_images, output_path, quality)
    
    return result


if __name__ == "__main__":
    # 测试拼接引擎
    engine = SplicerEngine()
    print("拼接引擎初始化完成")
