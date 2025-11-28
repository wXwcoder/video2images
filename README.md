# 视频抽帧工具

一个简单易用的视频抽帧工具，可以将视频文件按照指定间隔提取为图片。

## 功能特性

- 🎥 支持从视频文件中按指定间隔抽取帧
- 📁 支持多种视频格式：.avi、.mp4、.mov、.mkv、.wmv、.flv、.webm、.mpeg/.mpg
- 📏 可以自定义输出图片的宽度和高度
- 📐 保持原始视频的宽高比
- 📁 自动创建输出目录，无需手动创建
- 🖥️ 提供命令行界面，方便批量处理
- 🚀 支持编译为可执行文件，无需安装Python环境

## 项目结构

```
video2imgs/
├── main.py              # 主程序文件
├── requirements.txt     # 项目依赖
├── start.bat            # Windows批处理文件
├── video/               # 视频文件目录
│   └── video.mp4        # 示例视频文件
├── images/              # 输出图片目录
│   └── video.mp4_Inter30/  # 示例输出目录
├── build/               # 构建相关文件
├── dist/                # 构建输出目录
└── video2images.exe     # 编译后的可执行文件
```

## 安装说明

### 方法一：直接使用可执行文件

1. 从项目根目录获取 `video2images.exe` 文件
2. 直接运行即可，无需安装Python环境

### 方法二：使用Python源码运行

1. 确保已安装Python 3.6+环境
2. 克隆或下载项目到本地
3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
4. 运行主程序：
   ```bash
   python main.py [参数]
   ```

## 使用方法

### 使用可执行文件

在命令行中运行：

```bash
video2images.exe --video [视频路径] --inter [抽帧间隔] --width [宽度] --height [高度]
```

### 使用Python源码

```bash
python main.py --video [视频路径] --inter [抽帧间隔] --width [宽度] --height [高度]
```

### 使用批处理文件

修改 `start.bat` 文件中的参数，然后双击运行：

```bash
video2images.exe --video video/video.mp4 --inter 30 --width 800 --height 800
```

## 参数说明

| 参数 | 简写 | 类型 | 默认值 | 说明 |
|------|------|------|--------|------|
| --video | -v | string | None | 视频文件路径（必填） |
| --inter | -i | int | 30 | 抽帧间隔，每多少帧抽取一张图片 |
| --width | -w | int | None | 输出图片宽度，保持原视频比例 |
| --height | -H | int | None | 输出图片高度，保持原视频比例 |

## 示例

### 示例1：基本使用

```bash
python main.py --video video/video.mp4 --inter 30
```

将 `video/video.mp4` 视频按照每30帧抽取一张图片，保持原始尺寸，输出到 `images/video.mp4_Inter30` 目录。

### 示例2：指定输出尺寸

```bash
python main.py --video video/video.mp4 --inter 60 --width 1280
```

将 `video/video.mp4` 视频按照每60帧抽取一张图片，输出图片宽度为1280像素，高度按比例计算，输出到 `images/video.mp4_Inter60` 目录。

### 示例3：同时指定宽高

```bash
python main.py --video video/video.mp4 --inter 15 --width 800 --height 600
```

将 `video/video.mp4` 视频按照每15帧抽取一张图片，输出图片保持原始比例，最大宽高不超过800x600像素，输出到 `images/video.mp4_Inter15` 目录。

## 输出说明

- 抽取的图片默认保存到 `images/[视频文件名]_Inter[抽帧间隔]` 目录
- 图片命名格式：`[视频文件名]_[帧序号].jpg`，其中帧序号为6位数字，不足前面补0
- 例如：`video_000000.jpg`、`video_000030.jpg` 等

## 构建可执行文件

如果需要重新构建可执行文件，可以使用PyInstaller：

```bash
pip install pyinstaller
pyinstaller -F main.py --name video2images
```

构建完成后，可执行文件将生成在 `dist/` 目录下。

## 依赖

- opencv-python
- argparse（Python标准库）
- os（Python标准库）
- shutil（Python标准库）

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 更新日志

### v1.0.0
- 初始版本
- 支持视频抽帧功能
- 支持自定义抽帧间隔
- 支持自定义输出尺寸
- 支持保持原始宽高比