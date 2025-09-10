import cv2
import mediapipe as mp
import math
import socketio

# Initialize Socket.IO client
sio = socketio.Client()

# Try to connect to Flask-SocketIO server
try:
    sio.connect('http://127.0.0.1:5000')  # use 127.0.0.1 instead of localhost
    print("✅ Connected to server")
except Exception as e:
    print("❌ Connection failed:", e)

# MediaPipe setup
mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

def distance(p1, p2):
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)

def detect_gesture(landmarks):
    index_finger = landmarks[8]
    thumb = landmarks[4]
    wrist = landmarks[0]

    if distance(index_finger, thumb) < 0.05:
        return "PINCH"
    if index_finger.x < 0.2:
        return "POINT_LEFT"
    if distance(index_finger, wrist) > 0.3:
        return "OPEN_PALM"
    return None

def main():
    cap = cv2.VideoCapture(0)
    with mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7
    ) as hands:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(rgb)

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    # Draw landmarks on hand
                    mp_drawing.draw_landmarks(
                        frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
                    )

                    # Detect gesture
                    gesture = detect_gesture(hand_landmarks.landmark)
                    if gesture:
                        print("✋ Gesture detected:", gesture)
                        sio.emit('gesture', {'type': gesture})

            # Show video feed
            cv2.imshow("Gesture Recognition", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()
    sio.disconnect()
    print("👋 Disconnected from server")

if __name__ == "__main__":
    main()
