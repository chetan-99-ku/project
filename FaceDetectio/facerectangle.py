import cv2
import cv2.data
model= cv2.data.haarcascades+"haarcascade_frontalface_default.xml"
classifier=cv2.CascadeClassifier(model)
camera =cv2.VideoCapture(0)
while True:
    _, image=camera.read()
    faces=classifier.detectMultiScale(image,1.3,5)
    for face in faces:
        x=face[0]
        y=face[1]
        w=face[2]
        h=face[3]
        image=cv2.rectangle(image,(x,y),(x+w,y+h),(0,0,255),3)
        cv2.imshow("faces",image)
        if cv2.waitKey(1)==ord('q'):
            break
