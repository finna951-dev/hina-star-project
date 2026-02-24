# translator.py
# 同時支援全寫與縮寫，確保萬無一失
ZODIAC_TRANS = {
    # 縮寫版 (kerykeion 有時會回傳這個)
    "Ari": "牡羊座", "Tau": "金牛座", "Gem": "雙子座", 
    "Can": "巨蟹座", "Leo": "獅子座", "Vir": "處女座", 
    "Lib": "天秤座", "Sco": "天蠍座", "Sag": "射手座", 
    "Cap": "摩羯座", "Aqu": "水瓶座", "Pis": "雙魚座",

    # 全寫版 (預防萬一)
    "Aries": "牡羊座", "Taurus": "金牛座", "Gemini": "雙子座", 
    "Cancer": "巨蟹座", "Leo": "獅子座", "Virgo": "處女座", 
    "Libra": "天秤座", "Scorpio": "天蠍座", "Sagittarius": "射手座", 
    "Capricorn": "摩羯座", "Aquarius": "水瓶座", "Pisces": "雙魚座"
}