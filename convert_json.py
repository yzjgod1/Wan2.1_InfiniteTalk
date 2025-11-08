import base64
import json
from pathlib import Path

# 输入文件路径
image_path = Path("/workspace/IA_to_V/photo.jpg")
audio_path = Path("/workspace/IA_to_V/audio.mp3")

# 输出 JSON 文件路径
output_json = Path("/workspace/IA_to_V/test_input.json")

# 读取文件并转换为 Base64
def file_to_base64(file_path: Path) -> str:
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

image_b64 = file_to_base64(image_path)
audio_b64 = file_to_base64(audio_path)

# 构建 JSON 数据（没有 prompt）
json_data = {
    "input": {
        "image_base64": image_b64,
        "audio_base64": audio_b64
    }
}

# 保存 JSON 文件
output_json.parent.mkdir(parents=True, exist_ok=True)
with open(output_json, "w") as f:
    json.dump(json_data, f, indent=4)

print(f"test_input.json 已生成: {output_json}")
