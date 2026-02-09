import numpy as np
import cv2 as cv
import matplotlib.pyplot as plt
import sys


def affineTransform(filename):
    img = cv.imread(filename)
    assert img is not None, "file could not be read, check with os.path.exists()"
    
    height = img.shape[0]
    width = img.shape[1]

    # rather than using hardcoded values, we need to come up with a solution that
    # works for any image of any size
    # affine transform rwquires 3 points that are not collinear (uses 2 x 3 matrix)
    # we would ideally want to form a triangle, which gives us enough info to determine: rotation, scaling, translation and skew
    # pick points relative to image size & not all in one line
    
    # TODO: adjust pts1 and pts2 AFTER receiving actual image

    # source points - - - - - - - - - - - - - - - - - - -
    # where points are now 
    pts1 = np.float32([
                    [0.2*width,0.2*height],
                    [0.8*width,0.2*height],
                    [0.2*width,0.8*height]
                    ])
   
    # destination points - - - - - - - - - - - - - - - - -
    # where points should go
    pts2 = np.float32([
                    [0.3*width, 0.3*height],
                    [0.7*width, 0.1*height],
                    [0.2*width, 0.9*height]
                    ])

    
    M = cv.getAffineTransform(pts1,pts2)
    
    dst = cv.warpAffine(img,M,(width,height))

    # openCV uses bgr, matplotlib expects rgb
    img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
    dst_rgb = cv.cvtColor(dst, cv.COLOR_BGR2RGB)
    
    plt.subplot(121),plt.imshow(img_rgb),plt.title('Input')
    plt.subplot(122),plt.imshow(dst_rgb),plt.title('Output')
    plt.show()

def perspectiveTransform(filename):
    img = cv.imread(filename)
    assert img is not None, "file could not be read, check with os.path.exists()"
    rows,cols,ch = img.shape
    
    pts1 = np.float32([
                    [56,65],
                    [368,52],
                    [28,387],
                    [389,390]
                    ])
    
    pts2 = np.float32([
                    [0,0],
                    [300,0],
                    [0,300],
                    [300,300]
                    ])
    
    M = cv.getPerspectiveTransform(pts1,pts2)
    
    dst = cv.warpPerspective(img,M,(300,300))
    
    plt.subplot(121),plt.imshow(img),plt.title('Input')
    plt.subplot(122),plt.imshow(dst),plt.title('Output')
    plt.show()

# run from terminal like: python3 affine.py [path to img file]
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 affine.py [filepath]")
    else:
        affineTransform(sys.argv[1])