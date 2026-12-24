import cv2,numpy as np,sys
# mont.py out f1 f2 ... (2 par ligne)
a=[cv2.imread('/tmp/'+f+'.jpg') for f in sys.argv[2:]]
if len(a)%2:a.append(np.zeros_like(a[0]))
cv2.imwrite('/tmp/'+sys.argv[1]+'.jpg',np.vstack([np.hstack(a[i:i+2]) for i in range(0,len(a),2)]),[1,85])
