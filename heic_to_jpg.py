import os
import subprocess
import sys

# --- 自動安裝套件功能 ---
def install_requirements():
    try:
        import PIL
        from pillow_heif import register_heif_opener
    except ImportError:
        print("偵測到缺少必要套件，正在為您安裝 pillow 與 pillow-heif...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow", "pillow-heif"])
        print("安裝完成！\n")

# 執行安裝檢查
install_requirements()

from PIL import Image
from pillow_heif import register_heif_opener

# 註冊解碼器，讓 Pillow 支援 HEIC
register_heif_opener()

def batch_convert_heic_to_jpg(source_folder='.'):
    # 1. 建立輸出資料夾
    output_folder = os.path.join(source_folder, "High_Quality_JPGs")
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # 2. 篩選檔案
    files = [f for f in os.listdir(source_folder) if f.lower().endswith('.heic')]
    
    if not files:
        print("❌ 資料夾內找不到任何 .heic 檔案")
        return

    print(f"📂 找到 {len(files)} 個檔案，準備開始轉檔（畫質優先）...")

    for filename in files:
        input_path = os.path.join(source_folder, filename)
        # 移除原副檔名並加上 .jpg
        output_filename = os.path.splitext(filename)[0] + ".jpg"
        output_path = os.path.join(output_folder, output_filename)

        try:
            with Image.open(input_path) as img:
                # 關鍵參數：
                # quality=100: 停用 JPEG 壓縮失真
                # subsampling=0: 停用色度抽樣，保留最完整的色彩細節
                # keep_exif: 如果想保留拍攝時間、GPS 等資訊，可加入 exif=img.info.get('exif')
                img.save(
                    output_path, 
                    "JPEG", 
                    quality=100, 
                    subsampling=0, 
                    exif=img.info.get("exif")
                )
            print(f"✅ 成功: {filename} -> {output_filename}")
        except Exception as e:
            print(f"❌ 失敗: {filename}, 錯誤: {e}")

    print(f"\n✨ 轉檔完成！")
    print(f"📍 檔案存放在：{os.path.abspath(output_folder)}")

if __name__ == "__main__":
    # 預設處理程式檔案所在的資料夾
    batch_convert_heic_to_jpg()