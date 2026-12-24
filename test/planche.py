import cv2,sys,numpy as np,glob
n=int(sys.argv[2]);a=int(sys.argv[3]) if len(sys.argv)>3 else 0;I=[cv2.resize(cv2.imread(f'/tmp/f{i}.jpg'),(640,360),interpolation=cv2.INTER_AREA) for i in range(a,n+1)]
while len(I)%3:I.append(np.zeros_like(I[0]))
cv2.imwrite(f'/tmp/{sys.argv[1]}.jpg',np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,82])
