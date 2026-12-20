import cv2                              
import mediapipe as mp                   
import time                              
import os

cap = cv2.VideoCapture(0)               

mpHands = mp.solutions.hands             
hands = mpHands.Hands()                  
mpDraw = mp.solutions.drawing_utils      

drawSpec = mpDraw.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2)

pTime = 0                              
cTime = 0                              
 
while True:                              
    success, img = cap.read()          
    if not success:      
        print("Failed to capture image") 
        break
    img = cv2.flip(img, 1)                         
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  
    result = hands.process(imgRGB)                 

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            
            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS, drawSpec, drawSpec)

    cTime = time.time()
    fps = int(1 / (cTime - pTime))                
    pTime = cTime

    cv2.putText(img, f"FPS: {fps}", (20, 50), cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 0, 0), 2)

    cv2.imshow("Image", img)

    if cv2.waitKey(1) & 0xFF == ord('a'):
        break

cap.release()                      
cv2.destroyAllWindows()               
