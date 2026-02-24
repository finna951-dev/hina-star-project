from flask import Flask, render_template, request
from kerykeion import AstrologicalSubjectFactory  # 星盤計算
from engine import generate_analysis
from translator import ZODIAC_TRANS # 英轉中字典

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        # 1. 從網頁抓取使用者填寫的資料
        name = request.form.get("name", "朋友")
        year = int(request.form.get("year"))
        month = int(request.form.get("month"))
        day = int(request.form.get("day"))
        hour = int(request.form.get("hour"))
        minute = int(request.form.get("minute"))
        city = request.form.get("city", "Taipei")


        # 1. 建立對象
        subject = AstrologicalSubjectFactory.from_birth_data(
            name, year, month, day, hour, minute, city=city, nation="TW"
        )

        # 2. 取得英文星座
        sun_en = subject.sun.sign   
        moon_en = subject.moon.sign
        
        # 3. 翻譯成中文 (這一步如果找不到會變 None)
        sun_cn = ZODIAC_TRANS.get(sun_en)  
        moon_cn = ZODIAC_TRANS.get(moon_en)

        # 4. 丟進解析引擎
        result = generate_analysis(sun_cn, moon_cn, name)
        
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)