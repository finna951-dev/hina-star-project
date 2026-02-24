from data import SUN_DATA, MOON_DATA

def generate_analysis(sun, moon, name):
    sun_text = SUN_DATA.get(sun, "")
    moon_text = MOON_DATA.get(moon, "")

    healing_message = "這不是命運的答案，而是幫助你更認識自己的線索。慢一點、對自己溫柔一點，其實你已經很努力了。"

    result = f"""
{name}，你給人的感覺帶有【{sun}】的特質：
{sun_text}

但你的內在情緒模式其實更接近【{moon}】：
{moon_text}

{healing_message}
"""
    return result
