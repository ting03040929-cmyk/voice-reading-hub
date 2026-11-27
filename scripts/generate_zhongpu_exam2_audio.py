import os
import wave
import tempfile
import win32com.client
import lameenc

out_dir = os.path.join(os.path.dirname(__file__), "..", "materials", "audio", "zhongpu-115-exam2")
out_dir = os.path.abspath(out_dir)
os.makedirs(out_dir, exist_ok=True)
print(f"Output directory: {out_dir}")

# Initialize SAPI SpVoice
voice = win32com.client.Dispatch("SAPI.SpVoice")
voice.Rate = -1  # slightly slower for special education students

# Choose Taiwanese voice (Hanhan or Yating)
installed_voices = voice.GetVoices()
selected_token = None
for token in installed_voices:
    desc = token.GetDescription().lower()
    tid = token.Id.lower()
    if "hanhan" in desc or "hanhan" in tid:
        selected_token = token
        break
    if "yating" in desc or "yating" in tid:
        selected_token = token

if selected_token:
    voice.Voice = selected_token
    print(f"Using SAPI Voice: {selected_token.GetDescription()}")
else:
    print(f"Using default Voice: {voice.Voice.GetDescription()}")

def tts_to_mp3(text: str, filename: str):
    target_mp3 = os.path.join(out_dir, filename)
    if os.path.exists(target_mp3) and os.path.getsize(target_mp3) > 0:
        return

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp_wav = tmp.name

    try:
        file_stream = win32com.client.Dispatch("SAPI.SpFileStream")
        file_stream.Open(tmp_wav, 3)  # 3 = SSFMCreateForWrite
        voice.AudioOutputStream = file_stream
        voice.Speak(text)
        file_stream.Close()
        voice.AudioOutputStream = None

        with wave.open(tmp_wav, "rb") as w:
            n_channels = w.getnchannels()
            sample_rate = w.getframerate()
            pcm_data = w.readframes(w.getnframes())

        encoder = lameenc.Encoder()
        encoder.set_bit_rate(128)
        encoder.set_in_sample_rate(sample_rate)
        encoder.set_channels(n_channels)
        encoder.set_quality(2)
        mp3_data = encoder.encode(pcm_data) + encoder.flush()

        with open(target_mp3, "wb") as f:
            f.write(mp3_data)
        print(f"Generated: {filename} ({len(mp3_data):,} bytes)")
    finally:
        if os.path.exists(tmp_wav):
            try:
                os.remove(tmp_wav)
            except Exception:
                pass

# 大題與導讀音訊
intros = [
    ("sec-fill-a-intro.mp3", "三大題第一部分，課文詞語選填。請從詞語框中選出適當的詞語，填入空格。"),
    ("word-xiangshou.mp3", "詞語：享受"),
    ("word-tongnian.mp3", "詞語：童年"),
    ("word-pianyi.mp3", "詞語：便宜"),
    ("word-shatang.mp3", "詞語：砂糖"),
    ("sec-fill-b-intro.mp3", "三大題第二部分，語詞填充。請從下面的語詞中選出適當的答案填入空格。"),
    ("word-anranshise.mp3", "語詞：黯然失色"),
    ("word-wuhuabamen.mp3", "語詞：五花八門"),
    ("word-xunse.mp3", "語詞：遜色"),
    ("word-huozhenjiaoshi.mp3", "語詞：貨真價實"),
    ("word-chuixiansanchi.mp3", "語詞：垂涎三尺"),
    ("word-mingwenxiaer.mp3", "語詞：名聞遐邇"),
    ("word-eqing.mp3", "語詞：俄頃"),
    ("word-xiaoshidaijin.mp3", "語詞：消失殆盡"),
    ("sec-choice-intro.mp3", "五、選擇題，注釋。每題2分，共16分。請選出正確的答案。"),
    ("sec-reading-intro.mp3", "六、閱讀理解。請根據吃冰的滋味課文回答問題。每題2分，共20分。"),
    ("sec-literacy-intro.mp3", "七、素養題。共8分。請仔細閱讀並回答問題。"),
    ("poster-info.mp3", "閱讀生活資料：消暑冰店夏日優惠公告。日期：7月1日到7月31日。營業時間：下午1點到晚上8點。優惠：紅豆冰棒一枝10元，買3枝送1枝。提醒：請排隊購買，吃完的竹桿請丟進垃圾桶。")
]

# 填充題 A 部分共用選項音訊 (Q01~Q04)
fill_a_options = [
    ("fill-a-opt-a.mp3", "選項A，享受"),
    ("fill-a-opt-b.mp3", "選項B，童年"),
    ("fill-a-opt-c.mp3", "選項C，便宜"),
    ("fill-a-opt-d.mp3", "選項D，砂糖")
]

# 填充題 B 部分共用選項音訊 (Q05~Q12)
fill_b_options = [
    ("fill-b-opt-a.mp3", "選項A，黯然失色"),
    ("fill-b-opt-b.mp3", "選項B，五花八門"),
    ("fill-b-opt-c.mp3", "選項C，遜色"),
    ("fill-b-opt-d.mp3", "選項D，貨真價實"),
    ("fill-b-opt-e.mp3", "選項E，垂涎三尺"),
    ("fill-b-opt-f.mp3", "選項F，名聞遐邇"),
    ("fill-b-opt-g.mp3", "選項G，俄頃"),
    ("fill-b-opt-h.mp3", "選項H，消失殆盡")
]

# 題目清單 (共 35 題)
questions = [
    # 三、填充 Part A (Q01~Q04)
    {"id": 1, "q": "第1題。夏日吃冰，是人生的一大空格。", "opts": []},
    {"id": 2, "q": "第2題。如果空格沒有冰，生活就會黯然失色。", "opts": []},
    {"id": 3, "q": "第3題。一枝冰棒只要一毛錢，實在有夠空格。", "opts": []},
    {"id": 4, "q": "第4題。糖廠的冰棒使用空格，不含糖精，乾淨又衛生。", "opts": []},

    # 三、填充 Part B (Q05~Q12)
    {"id": 5, "q": "第5題。夜市裡的小吃空格，有雞排、珍珠奶茶，還有烤玉米。提示：種類很多、各式各樣。", "opts": []},
    {"id": 6, "q": "第6題。看到桌上香噴噴的炸雞，弟弟口水都快流下來，真是空格。提示：非常想吃，口水快流下來。", "opts": []},
    {"id": 7, "q": "第7題。這家店的紅豆冰用料實在、價格公道，真是空格。提示：東西是真的，價錢也實在。", "opts": []},
    {"id": 8, "q": "第8題。這家老冰店空格，很多人從很遠的地方來買。提示：很有名，遠近的人都知道。", "opts": []},
    {"id": 9, "q": "第9題。老闆搖著刨冰機，空格就堆出一座小冰山。提示：一下子、很短的時間。", "opts": []},
    {"id": 10, "q": "第10題。新手機雖然好看，但是電池比舊手機還空格。提示：比不上、比較差。", "opts": []},
    {"id": 11, "q": "第11題。一場大雨過後，沙灘上的沙堡已經空格。提示：差不多都不見了。", "opts": []},
    {"id": 12, "q": "第12題。生日派對如果沒有蛋糕，好像就空格了。提示：失去光彩，變得不好玩。", "opts": []},

    # 五、選擇題，注釋 (Q13~Q20)
    {
        "id": 13,
        "q": "第13題。五花八門是什麼意思？",
        "opts": [
            ("a", "A，種類很多、各式各樣"),
            ("b", "B，只有一種"),
            ("c", "C，門壞掉了"),
            ("d", "D，很安靜")
        ]
    },
    {
        "id": 14,
        "q": "第14題。垂涎三尺是什麼樣子？",
        "opts": [
            ("a", "A，很想睡覺"),
            ("b", "B，非常想吃，口水快流下來"),
            ("c", "C，很生氣"),
            ("d", "D，頭髮很長")
        ]
    },
    {
        "id": 15,
        "q": "第15題。俄頃是指什麼？",
        "opts": [
            ("a", "A，很長的時間"),
            ("b", "B，一整年"),
            ("c", "C，一下子、很短的時間"),
            ("d", "D，明天")
        ]
    },
    {
        "id": 16,
        "q": "第16題。名聞遐邇是什麼意思？",
        "opts": [
            ("a", "A，很有名，遠近的人都知道"),
            ("b", "B，沒有人知道"),
            ("c", "C，名字很長"),
            ("d", "D，很吵鬧")
        ]
    },
    {
        "id": 17,
        "q": "第17題。遜色是什麼意思？",
        "opts": [
            ("a", "A，顏色很漂亮"),
            ("b", "B，比不上、比較差"),
            ("c", "C，非常好吃"),
            ("d", "D，很便宜")
        ]
    },
    {
        "id": 18,
        "q": "第18題。貨真價實是什麼意思？",
        "opts": [
            ("a", "A，東西是假的"),
            ("b", "B，價錢很貴"),
            ("c", "C，東西是真的，價錢也實在"),
            ("d", "D，東西賣完了")
        ]
    },
    {
        "id": 19,
        "q": "第19題。消失殆盡是什麼意思？",
        "opts": [
            ("a", "A，越來越多"),
            ("b", "B，差不多都不見了"),
            ("c", "C，剛剛出現"),
            ("d", "D，很好吃")
        ]
    },
    {
        "id": 20,
        "q": "第20題。黯然失色是什麼意思？",
        "opts": [
            ("a", "A，失去光彩，變得不好玩"),
            ("b", "B，顏色很鮮豔"),
            ("c", "C，天氣很熱"),
            ("d", "D，很快樂")
        ]
    },

    # 六、閱讀理解，吃冰的滋味 (Q21~Q30)
    {
        "id": 21,
        "q": "第21題。課文說，夏日做什麼事是人生的一大享受？",
        "opts": [
            ("a", "A，吃冰"),
            ("b", "B，游泳"),
            ("c", "C，睡覺"),
            ("d", "D，看電視")
        ]
    },
    {
        "id": 22,
        "q": "第22題。作者認為哪個年紀最適合吃冰？",
        "opts": [
            ("a", "A，幼稚園"),
            ("b", "B，小學到初中"),
            ("c", "C，大學"),
            ("d", "D，老年")
        ]
    },
    {
        "id": 23,
        "q": "第23題。作者小時候住在哪裡？",
        "opts": [
            ("a", "A，海邊"),
            ("b", "B，山上"),
            ("c", "C，糖廠宿舍"),
            ("d", "D，夜市旁邊")
        ]
    },
    {
        "id": 24,
        "q": "第24題。糖廠最受歡迎的冰棒是哪兩種？",
        "opts": [
            ("a", "A，芒果冰"),
            ("b", "B，花生冰和紅豆冰"),
            ("c", "C，巧克力冰"),
            ("d", "D，芋冰")
        ]
    },
    {
        "id": 25,
        "q": "第25題。那時候一枝冰棒要多少錢？",
        "opts": [
            ("a", "A，一毛錢"),
            ("b", "B，十元"),
            ("c", "C，一百元"),
            ("d", "D，不用錢")
        ]
    },
    {
        "id": 26,
        "q": "第26題。小孩子吃完冰棒，會把什麼蒐集起來做遊戲？",
        "opts": [
            ("a", "A，包裝紙"),
            ("b", "B，竹製的桿子"),
            ("c", "C，冰塊"),
            ("d", "D，糖精")
        ]
    },
    {
        "id": 27,
        "q": "第27題。刨冰常在哪裡賣？",
        "opts": [
            ("a", "A，百貨公司"),
            ("b", "B，樹蔭下的小攤子"),
            ("c", "C，學校教室"),
            ("d", "D，醫院")
        ]
    },
    {
        "id": 28,
        "q": "第28題。刨冰機飛快地搖轉時，冰屑像什麼一樣飛落？",
        "opts": [
            ("a", "A，雨滴"),
            ("b", "B，樹葉"),
            ("c", "C，雪花"),
            ("d", "D，星星")
        ]
    },
    {
        "id": 29,
        "q": "第29題。賣芋冰的小販騎什麼沿街叫賣？",
        "opts": [
            ("a", "A，機車"),
            ("b", "B，腳踏車"),
            ("c", "C，汽車"),
            ("d", "D，公車")
        ]
    },
    {
        "id": 30,
        "q": "第30題。課文最後說，最甜美的是什麼？",
        "opts": [
            ("a", "A，冰淇淋"),
            ("b", "B，紅豆冰"),
            ("c", "C，芋冰"),
            ("d", "D，童年的記憶")
        ]
    },

    # 七、素養題 (Q31~Q35)
    {
        "id": 31,
        "q": "第31題。小明看到媽媽買回來的蛋糕，口水都快流下來了。這時可以用課文中的哪一個詞？",
        "opts": [
            ("a", "A，遜色"),
            ("b", "B，垂涎三尺"),
            ("c", "C，俄頃"),
            ("d", "D，消失殆盡")
        ]
    },
    {
        "id": 32,
        "q": "第32題。小華想買芋冰。根據課文，賣芋冰的小販來的時候，會發出什麼聲音？",
        "opts": [
            ("a", "A，喇叭聲"),
            ("b", "B，鈴鐺聲"),
            ("c", "C，鼓聲"),
            ("d", "D，哨子聲")
        ]
    },
    {
        "id": 33,
        "q": "第33題。作者每到夏天吃冰，都會想起童年的往事。這讓我們感覺作者的心情怎麼樣？",
        "opts": [
            ("a", "A，懷念、開心"),
            ("b", "B，生氣、討厭"),
            ("c", "C，害怕、緊張"),
            ("d", "D，無聊、想睡")
        ]
    },
    {
        "id": 34,
        "q": "第34題。請閱讀生活資料，冰店下午幾點開始營業？",
        "opts": [
            ("a", "A，上午10點"),
            ("b", "B，下午1點"),
            ("c", "C，晚上8點")
        ]
    },
    {
        "id": 35,
        "q": "第35題。吃完冰棒的竹桿，要怎麼處理？",
        "opts": [
            ("a", "A，丟進垃圾桶"),
            ("b", "B，丟在地上"),
            ("c", "C，放在桌上")
        ]
    }
]

def main():
    print("--- 1. Generating Intros and Word Bank Audio ---")
    for fname, text in intros:
        tts_to_mp3(text, fname)

    print("--- 2. Generating Fill A & B Shared Options Audio ---")
    for fname, text in fill_a_options:
        tts_to_mp3(text, fname)
    for fname, text in fill_b_options:
        tts_to_mp3(text, fname)

    print("--- 3. Generating Question Audio and Options Audio ---")
    for item in questions:
        qid = item["id"]
        qnum_str = f"q{qid:02d}"
        tts_to_mp3(item["q"], f"{qnum_str}-question.mp3")

        for opt_key, opt_text in item["opts"]:
            tts_to_mp3(opt_text, f"{qnum_str}-opt-{opt_key}.mp3")

    print("All audio files generated successfully!")

if __name__ == "__main__":
    main()
