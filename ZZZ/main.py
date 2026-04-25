import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
from googletrans import Translator

duration = 5  # секунды записи
sample_rate = 44100

scores = 0
while scores >= 0:
    words_by_level = {
        "easy": ["cat", "dog", "apple", "milk", "sun"],
        "medium": ["banana", "school", "friend", "window", "yellow"],
        "hard": ["technology", "university", "information", "pronunciation", "imagination"]
    }

    difficulty = input('выбери сложность: easy, medium, hard')
    if difficulty == ('easy'):
        a = random.choice(words_by_level["easy"])
        print(a)
    elif difficulty == ('medium'):
        a = random.choice(words_by_level["medium"])
        print(a)
    elif difficulty == ('hard'):
        a = random.choice(words_by_level["hard"])
        print(a)

    print("🎙 Говори...")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("✅ Запись завершена, теперь распознаём...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-US")
        text = text.lower()
        if text == a:
            print("📝 Ты сказал:", text, "Ты получаешь балл!")
            if difficulty == ('easy'):
                scores += 1
            elif difficulty == ('medium'):
                scores += 2
            elif difficulty == ('hard'):
             scores += 3
            print('Твои баллы ', scores)
        else:
            print("📝 Ты сказал:", text, "Ты не получаешь балл(")
            scores -= 1
            print('Твои баллы ', scores)
    


    except sr.UnknownValueError:
        print("😕 Не удалось распознать речь.")
    except sr.RequestError as e:
        print(f"❗ Ошибка сервиса: {e}")

if scores <0:
    print('Вы проиграли!')
        


