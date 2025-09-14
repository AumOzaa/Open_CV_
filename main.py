import cv2 as cv

img = cv.imread('/media/aumoza/Strg_1/Hackathon/Ssit_hackthon/FreeCodeCamp_OpenCV/cat.webp')

cv.imshow('Cat',img) # The 'Cat' is the window name which will pop up.
cv.waitKey(0)