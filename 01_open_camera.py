import cv2 

cam = cv2.VideoCapture(0)

while True:
    ret, frame = cam.read()

    
    myFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow('frame' , myFrame)

    user = input()

    if user == "1":
        cv2.imwrite("pic.jpg", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
        cv2.destroyAllWindows()