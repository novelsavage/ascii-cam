import cv2
import sys
import time

# 関数定義
def frame_to_ascii(frame, cols=80, rows=24, chars=" ._*896"): # ()内はデフォルト値
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # opencvで取ってきたカメラ映像を白黒に
    h, w = gray.shape # opencvで取ってきたサイズそのまま
    new_w = cols
    new_h = rows
    resized = cv2.resize(gray, (new_w, new_h)) # リサイズ
    
    lines = []
    for row in resized:
        lines.append("".join(chars[int(p) * len(chars) // 256] for p in row))
        # 各ピクセルの輝度（P）に応じて文字を選んでつなげる　輝度は0~255の256段階で表されるので設定した文字列の文字数で割って決定
    return "\n".join(lines) # 改行コードのスラッシュNでつなげて表示

# 設定、パラメータ（変更可能）
COLS = 120          # 横の文字数
ROWS = 40           # 縦の文字数
ASCII_CHARS = " .oO@"  # 使用する文字（濃→淡）
FPS = 60            # フレームレート

cap = cv2.VideoCapture(0)

if not cap.isOpened(): # isopened()はT/Fを返す
    print("エラー: カメラを開けませんでした。")
    exit(1) #1はエラーで終了

print("アスキーカメラを開始しました。\n")
time.sleep(1) #1秒待つ（バッファ）

frame_delay = 1.0 / FPS # 何秒待つか計算

# カーソルを非表示にする（いらない、オプション）
sys.stdout.write("\033[?25l") # \033[?25lはカーソルを消すエスケープシーケンス
sys.stdout.flush()

try:
    while True:
        start_time = time.time() # プログラムの基準時間を設定
        
        ret, frame = cap.read() # カメラからその1枚の画像を読み取る
        if not ret:
            break
        
        frame = cv2.flip(frame, 1) # flipで左右反転　鏡みたいに
        
        ascii_img = frame_to_ascii(frame, COLS, ROWS, ASCII_CHARS) # さっきのframe_to_ascii関数をユーザー設定で上書きして呼び出し
        
        # カーソルを先頭に戻して上書き（画面クリアより速い？）
        sys.stdout.write("\033[H") #/033[Hはカーソルを先頭に戻すエスケープシーケンス
        sys.stdout.write(ascii_img) # 同じ場所に上書き
        sys.stdout.flush()
        
        # フレームレート制限
        elapsed = time.time() - start_time
        sleep_time = frame_delay - elapsed
        if sleep_time > 0:
            time.sleep(sleep_time)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    # プログラムが終わってもカーソルが消えたままにならないように
    sys.stdout.write("\033[?25h") #\033[?25hはカーソルを表示するエスケープシーケンス
    sys.stdout.flush()
    cap.release()