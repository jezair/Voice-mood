from pydub import AudioSegment
import uuid
import os

def convert_to_wav(input_path: str) -> str:
    audio = AudioSegment.from_file(input_path)
    out_path = f"/tmp/{uuid.uuid4()}.wav"
    audio.export(out_path, format="wav")
    return out_path
