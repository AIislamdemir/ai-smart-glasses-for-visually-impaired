# src/speech/tts.py
from __future__ import annotations


class TextToSpeech:
    """
    Text-to-Speech abstraction layer.
    For now, messages are printed to the console.
    Offline TTS (espeak-ng) will be integrated later.
    """

    def __init__(self, language: str = "tr") -> None:
        self.language = language

    def speak(self, message: str) -> None:
        if not message:
            return
        print(f"[TTS-{self.language.upper()}] {message}")
