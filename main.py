import pyaudio
import wave
import keyboard
import time
import numpy as np

OUTPUT_DEVICE = 58

def tocar_audio(arquivo: str, output_device_index: int, volume: float, buffer: int = 1024):
    try:
        wf = wave.open(arquivo, 'rb')

        p = pyaudio.PyAudio()

        stream = p.open(
            format=p.get_format_from_width(wf.getsampwidth()), 
            channels=wf.getnchannels(),
            rate=wf.getframerate(),
            output=True,
            output_device_index=output_device_index)

        data = wf.readframes(buffer)

        while data:
            audio_data = np.frombuffer(data, dtype=np.int16)

            ajuste_audio = (audio_data * volume).astype(np.int16)
            ajuste_data = ajuste_audio.tobytes()

            stream.write(ajuste_data)

            data = wf.readframes(buffer)

        stream.stop_stream()
        stream.close()
        p.terminate()

        time.sleep(1)
    except SystemError as err:
        print(f'Erro ao reproduzir som: {err.msg}')

def mapear_hotkey(caminho_audio: str, hotkey: str, volume: float):
    keyboard.add_hotkey(hotkey, lambda: tocar_audio(caminho_audio, OUTPUT_DEVICE, volume))

def buscar_atalhos():
    with open('mapper.csv', 'r', encoding='utf-8') as arq_audios:
        for linha in arq_audios:
            valores = linha.strip().split(';')

            vol = float(valores[2] if len(valores) > 1 else 1)

            mapear_hotkey('audios/'+valores[0], valores[1], vol * 0.25)
            print(f"Mapeado aúdio {valores[0]} no atalho {valores[1]}")

def recarregar():
    keyboard.unhook_all()
    keyboard.add_hotkey('ctrl+shift+num -', recarregar)
    buscar_atalhos()

def encerrar():
    keyboard.unhook_all()
    # keyboard.press_and_release('esc')
    exit()

keyboard.add_hotkey('ctrl+shift+num -', recarregar)

buscar_atalhos()

keyboard.wait('ctrl+esc')

encerrar()