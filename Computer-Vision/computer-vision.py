import numpy as np
import matplotlib.pyplot as plt
# %matplotlib inline
import cv2
blank_image=np.zeros((500,500,3),dtype="uint8")
blank_image.shape
plt.imshow(blank_image)
# this rectangle is drawn on the blank image with the help of cv2.rectangle() function. The first argument is the image, second argument is the starting point of the rectangle, third argument is the ending point of the rectangle, fourth argument is the color of the rectangle in BGR format, and fifth argument is the thickness of the rectangle. If we want to fill the rectangle with color, we can pass -1 as the thickness.
cv2.rectangle(blank_image,pt1=(200,200),pt2=(300,300),color=(0, 0, 255), thickness=-1)
plt.imshow(blank_image)
# this circle is drawn on the blank image with the help of cv2.circle() function. The first argument is the image, second argument is the center of the circle, third argument is the radius of the circle, fourth argument is the color of the circle in BGR format, and fifth argument is the thickness of the circle. If we want to fill the circle with color, we can pass -1 as the thickness.
cv2.circle(img=blank_image,center=(400,400),radius=50,color=(255, 0, 0), thickness=-5)
plt.imshow(blank_image)
# this is line is drawn on the blank image with the help of cv2.line() function. The first argument is the image, second argument is the starting point of the line, third argument is the ending point of the line, fourth argument is the color of the line in BGR format, and fifth argument is the thickness of the line.
blank_image=np.zeros(shape=(512,512,3),dtype=np.uint16)
cv2.line(blank_image,pt1=(0,0),pt2=(512,512),color=(102,255,255),thickness=5)
line_type=cv2.LINE_AA
plt.imshow(blank_image)
# putting text on the image with the help of cv2.putText() function. The first argument is the image, second argument is the text to be put on the image, third argument is the starting point of the text, fourth argument is the font type, fifth argument is the font scale, sixth argument is the color of the text in BGR format, and seventh argument is the thickness of the text.
blank_image=np.zeros(shape=(512,512,3),dtype=np.uint16)
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(blank_image,text="Hello",org=(10,500),fontFace=font,fontScale=4, color=(255,255,255),thickness=2,lineType=cv2.LINE_AA)
plt.imshow(blank_image)
# cv2.polyline() function is used to draw a polygon on the image. The first argument is the image, second argument is the points of the polygon, third argument is a boolean value indicating whether the polygon is closed or not, fourth argument is the color of the polygon in BGR format, and fifth argument is the thickness of the polygon.
blank_image=np.zeros(shape=(512,512,3),dtype=np.uint8)
vertices=np.array([[100,300],[200,200],[400,300],[200,400]],np.int32)
pts=vertices.reshape(-1,1,2)
cv2.polylines(blank_image,[pts],isClosed=True,color=(255,0,0),thickness=4)
plt.imshow(blank_image)
# slicing and indexing in computer vision is 
# used to extract a region of interest (ROI) from an image.
# The ROI can be extracted by specifying the starting and ending
# points of the region in the form of a tuple. The first element
# of the tuple is the starting point and the second element is the ending point. The ROI can be extracted by using the slicing operator on the image array.
import numpy as np
matrix=np.arange(0,100)
reshaped_array=np.reshape(matrix,(10,10))
print(reshaped_array)
plt.imshow(reshaped_array,cmap="gray")
# slicing and indexing in computer vision is used to extract a region of interest (ROI) from an image. The ROI can be extracted by specifying the starting and ending points of the region in the form of a tuple. The first element of the tuple is the starting point and the second element is the ending point. The ROI can be extracted by using the slicing operator on the image array.
import numpy as np
matrix=np.arange(0,100)