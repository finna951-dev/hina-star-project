from engine import generate_analysis
from data import SUN_DATA, MOON_DATA

sun = input("請輸入太陽星座（英文小寫）: ").lower()
moon = input("請輸入月亮星座（英文小寫）: ").lower()

if sun not in SUN_DATA:
    print("❌ 找不到這個太陽星座，請重新執行程式")
    exit()

if moon not in MOON_DATA:
    print("❌ 找不到這個月亮星座，請重新執行程式")
    exit()

result = generate_analysis(sun, moon)

print("\n🌌 理性占星助手分析結果 🌌")
print(result)

with open("analysis_result.txt", "w", encoding="utf-8") as f:
    f.write(result)

print("\n📄 分析結果已儲存為 analysis_result.txt")

