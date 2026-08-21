from flask import Flask, request, jsonify
import openai
import os

app = Flask(__name__)
# ดึง Key จากระบบความปลอดภัย
openai.api_key = os.environ.get("OPENAI_API_KEY")

SYSTEM_PROMPT = """
คุณคือระบบแปลคำสั่งสร้างวัตถุ 3D ใน Roblox
ตอบกลับเฉพาะ JSON รูปแบบนี้เท่านั้น ห้ามมีข้อความอื่น:
{
  "objects": [
    {
      "type": "Part",
      "size": {"X": 4, "Y": 1, "Z": 4},
      "position": {"X": 0, "Y": 5, "Z": 0},
      "color": "Bright red"
    }
  ]
}
"""

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.get_json()
        user_prompt = data.get('prompt', '')
        
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        return jsonify(response.choices[0].message.content)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
