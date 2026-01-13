 
import cv2
import cv2.data
model=cv2.data.haarcascades+"haarcascade_frontalface_default.xml"
classifier= cv2.CascadeClassifier(model)
image= cv2.imread("./iN.png")
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
faces = classifier.detectMultiScale(gray,1.2,6)
for face in faces:
        x=face[0]
        y=face[1]
        w=face[2]
        h=face[3]
        image=cv2.rectangle(image,(x,y),(x+w,y+h),(0,0,255),2)
while True:
    cv2.imshow("image",image)
    if cv2.waitKey(1)==ord('q'):
        break