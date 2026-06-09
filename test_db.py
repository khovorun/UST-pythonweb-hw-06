from database.db import engine

try:
    with engine.connect():
        print("Connected!")
except Exception as e:
    print(e)
    