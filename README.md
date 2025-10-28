# 图片拼接工具

一个Python程序，能够将多张图片拼接到一起，以最接近正方形的方式展现。

## 功能特性

- ✅ 智能布局：自动计算最优的行列数，使拼接结果最接近正方形
- ✅ 格式支持：输入支持PNG和JPG格式，输出为高质量JPG
- ✅ 尺寸适配：自动调整图片尺寸，适合PC电脑显示
- ✅ 空白处理：对于无法填满的位置，自动留为空白
- ✅ 高质量输出：可调节JPG压缩质量
- ✅ 简单易用：命令行工具，使用方便

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本用法

```bash
python main.py 图片1.jpg 图片2.png 图片3.jpg 输出文件.jpg
```

### 使用通配符

```bash
python main.py *.jpg collage.jpg
```

### 扫描文件夹

```bash
python main.py --folder in/ 输出文件.jpg
python main.py -f in/ 输出文件.jpg
```

### 调节输出质量

```bash
python main.py --quality 90 图片1.jpg 图片2.jpg 输出文件.jpg
```

### 查看帮助

```bash
python main.py --help
```

## 布局示例

- 4张图片 → 2行2列
- 5张图片 → 2行3列（最后一个位置空白）
- 6张图片 → 2行3列
- 7张图片 → 3行3列（最后2个位置空白）
- 8张图片 → 3行3列（最后一个位置空白）
- 9张图片 → 3行3列

## 程序结构

```
spliced_pictures/
├── main.py              # 主程序入口
├── layout_calculator.py # 布局计算模块
├── image_processor.py   # 图片处理模块
├── splicer_engine.py    # 拼接引擎模块
├── requirements.txt     # 依赖包列表
└── README.md           # 使用说明
```

## 模块说明

### layout_calculator.py
- 计算最优的行列布局
- 处理空白位置

### image_processor.py
- 加载和验证图片
- 统一图片尺寸
- 格式转换（PNG转JPG）
- 处理透明通道

### splicer_engine.py
- 创建拼接画布
- 执行图片拼接
- 自动调整尺寸适应PC显示

### main.py
- 命令行接口
- 参数解析和验证
- 错误处理

## 技术细节

- 使用Pillow库进行图片处理
- 保持图片原始宽高比
- 自动缩放适应目标尺寸
- 白色背景填充空白区域
- 高质量JPG输出（默认95%质量）

## 注意事项

1. 确保输入图片文件存在且可读
2. 输出文件建议使用.jpg或.jpeg扩展名
3. 程序会自动处理PNG的透明通道，转换为白色背景
4. 对于大量图片，建议分批处理以避免内存问题

## 许可证

MIT License
