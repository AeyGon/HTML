from PIL import Image
import os

# 将此处替换为你存放图片的文件夹路径
folder_path = r"C:\Users\zyrenth\Desktop\MyHTML\work\img\octopath_images"

if not os.path.exists(folder_path):
    print(f"错误：文件夹路径不存在 - {folder_path}")
else:
    processed_count = 0
    for filename in os.listdir(folder_path):
        # 排除掉已经切好的图，只处理原始素材
        if filename.lower().endswith((".jpg", ".jpeg", ".png")) and not filename.startswith(("top_", "bottom_")):
            img_path = os.path.join(folder_path, filename)
            print(f"正在进行纯粹的横向对半切割：{filename}")
            img = Image.open(img_path)

            width, height = img.size

            # 计算横向高度的正中线
            mid_y = height // 2

            # 1. 保留上半张图 (从顶部切到中线)
            top_half = img.crop((0, 0, width, mid_y))
            top_half.save(os.path.join(folder_path, f"top_{filename}"))

            # 2. 保留下半张图 (从中线切到底部)
            bottom_half = img.crop((0, mid_y, width, height))
            bottom_half.save(os.path.join(folder_path, f"bottom_{filename}"))

            processed_count += 1

    if processed_count > 0:
        print(f"\n🎉 成功处理 {processed_count} 张图片！")
        print("图片已完成绝对的一分为二，没有任何多余操作。")
    else:
        print("未找到需要处理的原始图片文件。")