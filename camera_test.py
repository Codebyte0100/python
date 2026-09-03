import cv2
import numpy as np
from cvzone.HandTrackingModule import HandDetector

# کیمرہ چالو کریں
cap = cv2.VideoCapture(0)

# ہاتھ ڈیٹیکٹ کرنے والا ٹول (CVZone)
detector = HandDetector(detectionCon=0.8, maxHands=1)

canvas = None
xp, yp = 0, 0
draw_color = (255, 0, 255) # پرپل کلر

while True:
    success, img = cap.read()
    if not success:
        print("کیمرہ اوپن نہیں ہو سکا۔")
        break

    img = cv2.flip(img, 1) # Mirror view
    
    if canvas is None:
        canvas = np.zeros_like(img)

    # ہاتھ ڈھونڈیں
    hands, img = detector.findHands(img, draw=True)

    if hands:
        hand = hands[0]
        lmList = hand["lmList"] # ہاتھ کے تمام پوائنٹس
        fingers = detector.fingersUp(hand) # کھلی ہوئی انگلیاں [Thumb, Index, Middle, Ring, Pinky]

        x1, y1 = lmList[8][0], lmList[8][1] # Index Finger Tip

        # 1. اگر پورا ہاتھ کھلا ہے (پانچوں انگلیاں اوپر ہیں) -> ERASE (کینوس صاف کریں)
        if fingers == [1, 1, 1, 1, 1]:
            canvas = np.zeros_like(img)
            xp, yp = 0, 0
            cv2.putText(img, "CANVAS CLEARED", (200, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

        # 2. اگر صرف شہادت کی انگلی کھلی ہے -> DRAW (لکھیں/ڈرائنگ کریں)
        elif fingers[1] == 1 and fingers[2] == 0:
            cv2.circle(img, (x1, y1), 8, draw_color, cv2.FILLED)
            if xp == 0 and yp == 0:
                xp, yp = x1, y1

            cv2.line(canvas, (xp, yp), (x1, y1), draw_color, 7)
            xp, yp = x1, y1

        else:
            xp, yp = 0, 0

    # کینوس اور کیمرہ ویڈیو کا درست امتزاج (Fixed Channel Bug)
    img_gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, img_inv = cv2.threshold(img_gray, 50, 255, cv2.THRESH_BINARY_INV)
    img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)
    
    img = cv2.bitwise_and(img, img_inv)
    img = cv2.bitwise_or(img, canvas)

    cv2.imshow("Air Canvas", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()