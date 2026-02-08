from google.genai import types

try:
    print(f"SafetySetting: {types.SafetySetting}")
    print(f"HarmCategory: {types.HarmCategory}")
    print(f"HarmBlockThreshold: {types.HarmBlockThreshold}")
except AttributeError as e:
    print(e)
