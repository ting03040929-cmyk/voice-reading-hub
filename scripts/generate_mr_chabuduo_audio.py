import os
import wave
import tempfile
import win32com.client
import lameenc

out_dir = os.path.join(os.path.dirname(__file__), "..", "materials", "audio", "mr-chabuduo-vocab-quiz")
out_dir = os.path.abspath(out_dir)
os.makedirs(out_dir, exist_ok=True)
print(f"Output directory: {out_dir}")

# Initialize SAPI SpVoice
voice = win32com.client.Dispatch("SAPI.SpVoice")
voice.Rate = -1  # slightly slower, friendly for special ed students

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
        print(f"Skipping existing: {filename}")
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

audio_items = [
    # Intros
    ("intro-sec1.mp3", "第一大題：語詞配意思。在括號裡寫上正確意思的代號。選項有：A 一下停、一下又接著，沒有連在一起；B 很重視，要求做得很好；C 很在意小事，不肯吃虧；D 很多人都知道，名氣很大；E 有一點太……了；F 做事不小心，常常出錯；G 很細心、很聰明，不容易出錯；H 不緊張、不著急，慢慢地做。"),
    ("intro-sec2.mp3", "第二大題：選語詞填句子。從語詞盒裡選出合適的語詞，寫在空格上。每個語詞只用一次。語詞盒有：有名、講究、精明、粗心大意、不慌不忙、未免、斷斷續續、計較。"),

    # Section 1 Meaning Options (A ~ H)
    ("sec1-opt-A.mp3", "選項A：一下停、一下又接著，沒有連在一起。"),
    ("sec1-opt-B.mp3", "選項B：很重視，要求做得很好。"),
    ("sec1-opt-C.mp3", "選項C：很在意小事，不肯吃虧。"),
    ("sec1-opt-D.mp3", "選項D：很多人都知道，名氣很大。"),
    ("sec1-opt-E.mp3", "選項E：有一點太……了。"),
    ("sec1-opt-F.mp3", "選項F：做事不小心，常常出錯。"),
    ("sec1-opt-G.mp3", "選項G：很細心、很聰明，不容易出錯。"),
    ("sec1-opt-H.mp3", "選項H：不緊張、不著急，慢慢地做。"),

    # Section 1 Questions 1 ~ 8
    ("q01.mp3", "第1題。有名。括號。"),
    ("q02.mp3", "第2題。講究。括號。"),
    ("q03.mp3", "第3題。精明。括號。"),
    ("q04.mp3", "第4題。粗心大意。括號。"),
    ("q05.mp3", "第5題。不慌不忙。括號。"),
    ("q06.mp3", "第6題。未免。括號。"),
    ("q07.mp3", "第7題。斷斷續續。括號。"),
    ("q08.mp3", "第8題。計較。括號。"),

    # Section 2 Word Box (1 ~ 8)
    ("sec2-word-1.mp3", "有名。"),
    ("sec2-word-2.mp3", "講究。"),
    ("sec2-word-3.mp3", "精明。"),
    ("sec2-word-4.mp3", "粗心大意。"),
    ("sec2-word-5.mp3", "不慌不忙。"),
    ("sec2-word-6.mp3", "未免。"),
    ("sec2-word-7.mp3", "斷斷續續。"),
    ("sec2-word-8.mp3", "計較。"),

    # Section 2 Questions 9 ~ 16 (reading blank as "空格")
    ("q09.mp3", "第1題。臺灣的珍珠奶茶很空格，外國人也喜歡喝。"),
    ("q10.mp3", "第2題。奶奶穿衣服很空格，顏色一定要搭配好。"),
    ("q11.mp3", "第3題。哥哥很空格，一下子就發現店員找錯錢了。"),
    ("q12.mp3", "第4題。我太空格，把作業忘在家裡了。"),
    ("q13.mp3", "第5題。火災演練時，大家要空格地排隊走出教室。"),
    ("q14.mp3", "第6題。只是借一枝筆就要收錢，空格太小氣了。"),
    ("q15.mp3", "第7題。手機訊號不好，媽媽的聲音空格的。"),
    ("q16.mp3", "第8題。我們是好朋友，不要空格誰付的錢比較多。")
]

print(f"Generating {len(audio_items)} audio clips...")
for fn, text in audio_items:
    tts_to_mp3(text, fn)

print("Audio generation finished successfully!")
