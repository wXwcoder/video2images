import os
import cv2
import shutil
import argparse

def videoToImgs():
    # 添加命令行参数解析
    parser = argparse.ArgumentParser(description='视频抽帧工具')
    parser.add_argument('--video', '-v', type=str, default=None, help='视频文件路径')
    parser.add_argument('--inter', '-i', type=int, default=30, help='抽帧间隔，默认为30')
    parser.add_argument('--width', '-w', type=int, default=None, help='输出图片宽度，保持原视频比例')
    parser.add_argument('--height', '-H', type=int, default=None, help='输出图片高度，保持原视频比例')
    args = parser.parse_args()
    
    interlNum = args.inter # 从命令行参数获取抽帧间隔
    video_path = args.video  # 从命令行参数获取视频文件路径
    
    # 检查视频文件路径是否提供
    if video_path is None:
        print("错误：必须提供视频文件路径！")
        parser.print_help()
        return
    
    video_name = os.path.basename(video_path)  # 获取视频文件名
    
    # 每段视频长度大概10-15s，FPS=25
    # Resolution：1920X1080
    dst_folder = "./images"     # 图片存储到当前目录下的images文件夹
    os.makedirs(dst_folder, exist_ok=True)
    
    count = 0   # 已经排到的序号
    print(video_path)
    output_folder = os.path.join(dst_folder, video_name+"_Inter"+str(interlNum))

    if os.path.exists(output_folder):
        shutil.rmtree(output_folder)
    os.makedirs(output_folder)

    cap = cv2.VideoCapture(video_path)
    print(cap)
    if cap is None:
        print("打开视频失败: {}".format(video_path))
        return

    # 获取视频原始尺寸
    orig_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    orig_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"原视频尺寸: {orig_width}x{orig_height}")
    
    while 1:
        ret, frame = cap.read()
        # if frame is read correctly ret is True
        if not ret:
            print("无法读取视频:{}, 停止".format(video_name))
            break
        
        if count % interlNum != 0:
            count += 1
            continue
        
        # 计算缩放后的尺寸
        if args.width is not None or args.height is not None:
            # 获取原始宽高比
            aspect_ratio = orig_width / orig_height
            
            if args.width is not None and args.height is not None:
                # 同时指定了宽高，保持原比例，取较小的缩放比例
                scale_w = args.width / orig_width
                scale_h = args.height / orig_height
                scale = min(scale_w, scale_h)
                new_width = int(orig_width * scale)
                new_height = int(orig_height * scale)
            elif args.width is not None:
                # 只指定了宽度，按比例计算高度
                new_width = args.width
                new_height = int(new_width / aspect_ratio)
            else:
                # 只指定了高度，按比例计算宽度
                new_height = args.height
                new_width = int(new_height * aspect_ratio)
            
            # 缩放图片
            frame = cv2.resize(frame, (new_width, new_height), interpolation=cv2.INTER_AREA)
        
        frame_name = os.path.join(output_folder, "{}_{}.jpg".format(video_name.split('.')[0], str(count).zfill(6)))
        #frame_name = "{}_normal_{}.jpg".format(video_name, count)
        cv2.imwrite(frame_name, frame)
        # cv2.imencode('.jpg', frame)[1].tofile(frame_name)
        count += 1
        print(frame_name)

    # When everything done, release the capture
    cap.release()

    print('finished!')



videoToImgs()
