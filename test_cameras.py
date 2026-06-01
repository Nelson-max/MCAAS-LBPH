import cv2

print("Detecting cameras...\n")

working = []

for i in range(10):
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)

    if cap.isOpened():
        ret, frame = cap.read()

        if ret:
            print(f"[OK] Camera index {i} is working")
            working.append(i)
        else:
            print(f"[!] Camera index {i} opened but no frame")

        cap.release()

print("\nWorking cameras:", working)