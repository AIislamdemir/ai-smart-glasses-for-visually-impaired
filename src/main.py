# src/main.py
from __future__ import annotations
import time

from distance.ultrasonic import UltrasonicSensor
from speech.tts import TextToSpeech
from utils.config import (
    APP_NAME,
    APP_VERSION,
    DEMO_MODE,
    DEMO_DISTANCES_CM,
    LANGUAGE,
)


def categorize_distance(distance_cm: float) -> str:
    if distance_cm <= 50:
        return "near"
    if distance_cm <= 100:
        return "medium"
    if distance_cm <= 200:
        return "far"
    return "clear"


def generate_message(category: str, distance_cm: float) -> str:
    distance = int(distance_cm)

    if category == "near":
        return f"Warning. Obstacle very close. Approximately {distance} centimeters ahead."
    if category == "medium":
        return f"Caution. Obstacle detected at approximately {distance} centimeters."
    if category == "far":
        return f"Obstacle detected at approximately {distance} centimeters ahead."

    return ""


def main() -> None:
    print(f"{APP_NAME} - Version {APP_VERSION}")
    print(f"Running mode: {'DEMO' if DEMO_MODE else 'HARDWARE'}")

    sensor = UltrasonicSensor(
        demo_mode=DEMO_MODE,
        demo_values_cm=DEMO_DISTANCES_CM,
    )
    tts = TextToSpeech(language=LANGUAGE)

    last_category = None
    last_spoken_time = 0.0
    speech_cooldown_sec = 1.5

    for _ in range(20):  # Short demo loop
        distance = sensor.read_distance_cm()

        if distance is None:
            print("[SENSOR] Distance: N/A")
            time.sleep(0.3)
            continue

        category = categorize_distance(distance)
        print(f"[SENSOR] Distance: {distance:.1f} cm | Category: {category}")

        current_time = time.time()
        if category != "clear":
            if category != last_category or (current_time - last_spoken_time) > speech_cooldown_sec:
                message = generate_message(category, distance)
                tts.speak(message)
                last_category = category
                last_spoken_time = current_time

        time.sleep(0.3)

    print("Demo execution completed.")


if __name__ == "__main__":
    main()
