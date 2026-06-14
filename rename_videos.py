import os

# 👉 把这里改成你的视频文件夹路径
folder_path = r"C:\Users\JIANG\Desktop\video"

# 获取文件列表
files = os.listdir(folder_path)

# 排序（避免顺序乱）
files.sort()

count = 1

for filename in files:
    old_path = os.path.join(folder_path, filename)

    # 只处理文件（跳过文件夹）
    if os.path.isfile(old_path):
        # 获取扩展名
        ext = os.path.splitext(filename)[1]

        new_name = f"video_{count}{ext}"
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)
        print(f"已重命名: {filename} → {new_name}")

        count += 1

print("全部完成 ✅")