"""
图片处理器模块
负责图片的加载、格式转换和尺寸统一
"""

from PIL import Image
import os


class ImageProcessor:
    """图片处理器类"""
    
    def __init__(self, target_width=400, target_height=400):
        """
        初始化图片处理器
        
        Args:
            target_width (int): 目标宽度
            target_height (int): 目标高度
        """
        self.target_width = target_width
        self.target_height = target_height
    
    def load_image(self, image_path):
        """
        加载图片
        
        Args:
            image_path (str): 图片路径
            
        Returns:
            PIL.Image: 加载的图片对象
        """
        try:
            image = Image.open(image_path)
            return image
        except Exception as e:
            raise ValueError(f"无法加载图片 {image_path}: {str(e)}")
    
    def resize_image(self, image):
        """
        调整图片尺寸，保持宽高比
        
        Args:
            image (PIL.Image): 原始图片
            
        Returns:
            PIL.Image: 调整后的图片
        """
        # 计算缩放比例，保持宽高比
        width, height = image.size
        scale = min(self.target_width / width, self.target_height / height)
        
        new_width = int(width * scale)
        new_height = int(height * scale)
        
        # 调整图片尺寸
        resized_image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # 创建目标尺寸的画布，将图片居中放置
        canvas = Image.new('RGB', (self.target_width, self.target_height), (255, 255, 255))
        
        # 计算居中位置
        x_offset = (self.target_width - new_width) // 2
        y_offset = (self.target_height - new_height) // 2
        
        # 将调整后的图片粘贴到画布上
        canvas.paste(resized_image, (x_offset, y_offset))
        
        return canvas
    
    def convert_to_rgb(self, image):
        """
        将图片转换为RGB模式（处理PNG的透明通道）
        
        Args:
            image (PIL.Image): 原始图片
            
        Returns:
            PIL.Image: RGB模式的图片
        """
        if image.mode != 'RGB':
            # 创建白色背景
            background = Image.new('RGB', image.size, (255, 255, 255))
            
            if image.mode == 'RGBA':
                # 对于有透明通道的图片，将透明部分替换为白色
                background.paste(image, mask=image.split()[-1])
                return background
            else:
                # 其他模式直接转换
                return image.convert('RGB')
        return image
    
    def process_image(self, image_path):
        """
        完整处理单张图片
        
        Args:
            image_path (str): 图片路径
            
        Returns:
            PIL.Image: 处理后的图片
        """
        # 加载图片
        image = self.load_image(image_path)
        
        # 转换为RGB模式
        image = self.convert_to_rgb(image)
        
        # 调整尺寸
        image = self.resize_image(image)
        
        return image


def get_image_size_info(images):
    """
    获取图片尺寸信息
    
    Args:
        images (list): 图片对象列表
        
    Returns:
        dict: 尺寸信息
    """
    if not images:
        return {'width': 0, 'height': 0}
    
    # 所有图片应该有相同的尺寸
    width, height = images[0].size
    
    return {
        'width': width,
        'height': height,
        'total_width': width,
        'total_height': height
    }


if __name__ == "__main__":
    # 测试图片处理
    processor = ImageProcessor()
    print("图片处理器初始化完成")
