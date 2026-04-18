# ascii_cam

ターミナルにカメラ映像をリアルタイムでASCIIアート表示するPythonスクリプトです。

## 動作イメージ

```
     . . . . o o O O @
   . . . o O @ @ @ O o .
  . o O @ @ @ @ @ @ O . .
```

## 必要環境

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- Webカメラ

## セットアップ

```bash
git clone https://github.com/Novelsavage/ascii-cam.git
cd ascii-cam
uv sync
```

## 使い方

```bash
uv run python ascii_cam.py
```

終了するには `Ctrl+C` を押してください。

## カスタマイズ

`ascii_cam.py` の以下の定数を変更することで表示を調整できます。

| 定数 | デフォルト | 説明 |
|------|-----------|------|
| `COLS` | `120` | 横の文字数 |
| `ROWS` | `40` | 縦の文字数 |
| `ASCII_CHARS` | `" .oO@"` | 輝度に対応する文字（左が暗→右が明） |
| `FPS` | `60` | フレームレート上限 |

## 依存パッケージ

- [opencv-python](https://pypi.org/project/opencv-python/)
