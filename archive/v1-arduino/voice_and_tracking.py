import cv2
import serial
import time
import threading
import speech_recognition as sr
from ultralytics import YOLO

# --- CONFIGURATION ---
CAM_ID = 0  # YOUR FPV CAM INDEX (Check this!)
SERIAL_PORT = 'COM5'  # YOUR ARDUINO PORT (Check this!)
BAUD_RATE = 115200
MIC_INDEX = 3  # YOUR MICROPHONE INDEX (From previous test)

# MOVEMENT SETTINGS
RANGE_SMALL = 60  # Pixels: Use Wrist
RANGE_MED = 140  # Pixels: Use Elbow (Everything else is Shoulder)
DEADZONE = 40  # Pixels: Don't move if close enough

# INITIAL TARGET
current_target = "cell phone"
speech_cmd = "Listening..."

# LOAD AI MODEL
print("Loading AI Model...")
model = YOLO('yolov8n.pt')


# --- THREAD: AUDIO LISTENER ---
def audio_listener():
    global current_target, speech_cmd
    r = sr.Recognizer()
    try:
        m = sr.Microphone(device_index=MIC_INDEX)
        with m as source:
            r.adjust_for_ambient_noise(source)
        print("Microphone Ready.")

        while True:
            try:
                with m as s:
                    audio = r.listen(s, phrase_time_limit=3)
                text = r.recognize_google(audio).lower()
                speech_cmd = f"Heard: '{text}'"
                print(speech_cmd)

                # Check for object names
                for name in model.names.values():
                    if name in text:
                        current_target = name
                        print(f"NEW TARGET: {current_target}")
                        break
            except:
                pass
    except Exception as e:
        print(f"Mic Error: {e}")


# Start Audio Thread
t = threading.Thread(target=audio_listener, daemon=True)
t.start()

# --- MAIN LOOP ---
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2)  # Wait for Arduino reset
    print("Connected to Robot Hardware.")
except:
    ser = None
    print("WARNING: Arduino NOT connected. Running Simulation.")

print("Starting Camera...")
# Force MSMF for Windows (Fixes the 20s delay)
cap = cv2.VideoCapture(CAM_ID, cv2.CAP_MSMF)
cap.set(3, 640)
cap.set(4, 480)

if not cap.isOpened():
    print(f"CAMERA ERROR: Could not open Cam {CAM_ID}")
    print("Try changing CAM_ID to 0 or 2.")
    exit()

print(f"--- SYSTEM ONLINE. TRACKING: {current_target} ---")

while True:
    ret, frame = cap.read()
    if not ret: break

    # 1. Run AI Detection
    results = model(frame, verbose=False, conf=0.5)

    center_x, center_y = 320, 240
    cmd_log = "IDLE"
    target_box = None

    # 2. Find the Target Object
    for box in results[0].boxes:
        name = model.names[int(box.cls[0])]
        if name == current_target:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            obj_x, obj_y = (x1 + x2) // 2, (y1 + y2) // 2
            target_box = (obj_x, obj_y)

            # Draw Box & Label
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, name.upper(), (x1, y1 - 10), 0, 0.7, (0, 255, 0), 2)
            break

    # 3. Calculate Moves
    if target_box:
        ox, oy = target_box
        err_x = ox - center_x
        err_y = oy - center_y

        serial_cmd = ""

        # --- X-AXIS (STEPPER BASE) ---
        if abs(err_x) > DEADZONE:
            # IF CAMERA PANS WRONG WAY: Swap 'B_RIGHT' and 'B_LEFT' below
            if err_x > 0:
                serial_cmd = "B_RIGHT"
                cmd_log = "BASE RIGHT >>"
            else:
                serial_cmd = "B_LEFT"
                cmd_log = "<< BASE LEFT"

        # --- Y-AXIS (ARM HIERARCHY) ---
        if abs(err_y) > DEADZONE:
            # IF ARM MOVES WRONG WAY: Swap '+' and '-' below
            # Currently: Object is LOWER (err_y > 0) -> Send '+' (Increase Angle/Down)
            dir_sign = "+" if err_y > 0 else "-"
            dir_name = "DOWN" if err_y > 0 else "UP"

            abs_y = abs(err_y)

            # Which joint handles this?
            if abs_y < RANGE_SMALL:
                joint = "W"
                cmd_log = f"WRIST {dir_name}"
            elif abs_y < RANGE_MED:
                joint = "E"
                cmd_log = f"ELBOW {dir_name}"
            else:
                joint = "S"
                cmd_log = f"SHOULDER {dir_name}"

            # Combine commands (Base + Arm)
            if serial_cmd != "":
                # If we are moving Base, maybe pause Arm to be safe?
                # Or send both. Let's send Arm command as priority for now.
                serial_cmd = f"{joint}{dir_sign}"
            else:
                serial_cmd = f"{joint}{dir_sign}"

        # 4. Send to Arduino
        if ser and serial_cmd != "":
            ser.write((serial_cmd + "\n").encode())
            time.sleep(0.04)  # 40ms delay to prevent buffer flood

        # Visual Line to Target
        cv2.line(frame, (ox, oy), (center_x, center_y), (255, 0, 0), 2)

    # 5. Draw GUI Overlay
    # Ranges
    cv2.circle(frame, (center_x, center_y), RANGE_SMALL, (0, 255, 255), 1)
    cv2.circle(frame, (center_x, center_y), RANGE_MED, (0, 165, 255), 1)

    # Status Bar
    cv2.rectangle(frame, (0, 440), (640, 480), (0, 0, 0), -1)
    cv2.putText(frame, f"CMD: {cmd_log}", (10, 470), 0, 0.8, (0, 255, 255), 2)
    cv2.putText(frame, f"TARGET: {current_target.upper()}", (10, 30), 0, 0.7, (0, 0, 255), 2)
    cv2.putText(frame, f"MIC: {speech_cmd}", (10, 60), 0, 0.6, (200, 200, 200), 1)

    cv2.imshow("Project Arachnae: Final System", frame)
    if cv2.waitKey(1) == 27: break  # ESC to quit

if ser: ser.close()
cap.release()
cv2.destroyAllWindows()