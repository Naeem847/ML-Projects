import numpy as np
from pyparsing import col
x=[1,2,3,4,5]
type(x)
print(type(x))
arr=np.array(x)

print(arr)

print(type(arr))

print(type(arr))
arr=np.arange(1,13)
print(arr)
arr=np.arange(1,13,3)
print(arr)
arr=np.zeros((2,4))
print(arr)
arr=np.ones((2,4))
print(arr)
np.random.seed(0)
arr1=np.random.randint(10,1000,50)
arr1=arr1.reshape(5,10)
print(arr1)
# practice array 2
np.random.seed(0)
arr2=np.random.randint(10,1000,50)
arr2=arr2.reshape(5,10)
arr2.min()
arr2.mean()
arr2.argmin()
print(arr2.argmin())
column = 0
row=0
arr2[0:5,0:5]=2
print(arr2[0:5,0:5])
print("arr3")
arr3=arr2.copy()
print(arr3[0:5,0:5])



# image and RBG chinnel
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
image=Image.open(r"C:\Users\Admin\Pictures\new-naeempassportpic.png")
print(plt.imshow(image))
print(image.getbbox())
# print(image.size())
print(image.rotate(270))
image1=image.copy()
image.paste(image1(100,100))
print(image.save("C:\Users\Admin\Pictures\new-naeempassportpic123.png"))
import cv2
import numpy as np
img=cv2.imread("C:\\Users\\Admin\\Pictures\\my_pic\\img.png")

# Reduce image size
img = cv2.resize(img, (400, 400))

while True:
    cv2.imshow("image",img)
    if cv2.waitKey(1) & 0xFF==ord("q"):
        break

cv2.destroyAllWindows()    

# how to read videos capture
import cv2

cap=cv2.VideoCapture("E:\\ML-Projects\\Computer-Vision\\VID-20250401-WA0011.mp4")

while True:

    ret,frame=cap.read()
    cv2.imshow("video",frame)
    if cv2.waitKey(1) & 0xFF==ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

# videos basics in computer vision
import cv2
cap=cv2.VideoCapture(0)

ret,frame=cap.read()
gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
while True:
    ret,frame=cap.read()
    if not ret:
        break
    cv2.imshow("video",frame)
    if cv2.waitKey(1) & 0xFF==ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

# saving the videos

import cv2
cap=cv2.VideoCapture(0)

# define the codec and create VideoWriter object


writer=cv2.VideoWriter("output_me1.avi",cv2.VideoWriter_fourcc(*"XVID"),20,(640,480))

while True:

    ret,frame=cap.read()
    # gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)  
    # if not ret:
    #     break
    cv2.imshow("video",frame)
    writer.write(frame)
    if cv2.waitKey(1) & 0xFF==ord("q"):
        break

cap.release()
writer.release()
cv2.destroyAllWindows()

# from matplotlib.cm import gray
import numpy as np
import cv2 


cap = cv2.VideoCapture(0)

# Define codec
fourcc = cv2.VideoWriter_fourcc(*"XVID")

# Create VideoWriter object
writer = cv2.VideoWriter(
    "E:\\ML-Projects\\Computer-Vision\\output_me1.avi",
    fourcc,
    30,
    (600, 480),
    True
)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.resize(frame, (600, 480))

    cv2.imshow("Video", frame)

    writer.write(frame)

    if cv2.waitKey(1) & 0xFF == ord("r"):
        break

cap.release()
writer.release()
cv2.destroyAllWindows()



import cv2

cap = cv2.VideoCapture(0)

# Define codec and create VideoWriter
fourcc = cv2.VideoWriter_fourcc(*"XVID")

writer = cv2.VideoWriter(
    "output_me1.avi",
    fourcc,
    20,
    (640, 480)
)

while True:

    ret, frame = cap.read()

    # Check whether frame is captured
    if not ret:
        break

    # Resize frame
    frame = cv2.resize(frame, (640, 480))

    cv2.imshow("video", frame)

    # Write frame into output video
    writer.write(frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
writer.release()
cv2.destroyAllWindows()


# practise images in Computer Vision

import cv2

cap = cv2.VideoCapture(0)

# Define codec and create VideoWriter
fourcc = cv2.VideoWriter_fourcc(*"XVID")

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))


# top right corner coordinates

x=width//2
y=height//2

w=width//4
h=height//4
# writer = cv2.VideoWriter(
#     "output_me1.avi",
#     fourcc,
#     20,
#     (640, 480)
# )

while True:

    ret, frame = cap.read()

    # # Check whether frame is captured
    # if not ret:
    #     break
    cv2.rectangle(frame,(300,200),(400,300),(0,0,255),2)
    # # Resize frame
    # frame = cv2.resize(frame, (640, 480))

    cv2.imshow("video", frame)

    # Write frame into output video
    # writer.write(frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
# writer.release()
cv2.destroyAllWindows()
