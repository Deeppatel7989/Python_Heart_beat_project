import cv2
import numpy as np
import time

print("HEART RATE MONITOR USING WEBCAM")

name = input("Enter your name: ")

print("\nStarting Camera...")
time.sleep(2)

cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Camera not detected!")
    exit()

print("\nPlace your finger on webcam or sit in front of camera")
print("Press Q to Exit")

start_time = time.time()

while True:
    ret, frame = cam.read()

    if not ret:
        print("Failed to capture video")
        break

    # Flip camera
    frame = cv2.flip(frame, 1)

    # Convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Average red color value
    red_value = np.mean(rgb[:, :, 0])

    # Fake BPM Calculation (Project Purpose)
    bpm = int((red_value % 40) + 60)

    # Status
    if bpm < 60:
        status = "Low Heart Rate"
    elif bpm <= 100:
        status = "Normal Heart Rate"
    else:
        status = "High Heart Rate"

    # Display text
    cv2.putText(frame, f"Name: {name}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.putText(frame, f"Heart Rate: {bpm} BPM", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    cv2.putText(frame, f"Status: {status}", (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

    cv2.imshow("Heart Rate Monitor", frame)

    # Exit on Q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()

print("\nProgram Closed")