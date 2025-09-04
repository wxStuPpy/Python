import cv2

img=cv2.imread('../../image/test.png')

cv2.namedWindow('color',cv2.WINDOW_NORMAL)

def callback(int):
    pass

colorspace = [
    cv2.COLOR_BGR2RGB,    # BGR转RGB
    cv2.COLOR_BGR2HSV,    # BGR转HSV
    cv2.COLOR_BGR2YUV,    # BGR转YUV
    cv2.COLOR_BGR2GRAY,   # BGR转灰度图（单通道）
    cv2.COLOR_BGR2LAB     # BGR转LAB
]

cv2.createTrackbar('bar','color',0,len(colorspace),callback)

while True:
    index=cv2.getTrackbarPos('bar','color')
    if index==len(colorspace):
        break
    cvt_img=cv2.cvtColor(img,colorspace[index])
    cv2.imshow('color',cvt_img)
    if cv2.waitKey(22)&0xFF==ord('q'):
        break
cv2.destroyAllWindows()