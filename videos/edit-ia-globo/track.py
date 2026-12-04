import sys, json, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
src, model, out, t0, t1 = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
opts = vision.HandLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_path=model), running_mode=vision.RunningMode.VIDEO, num_hands=1, min_hand_detection_confidence=0.3, min_tracking_confidence=0.3)
lm = vision.HandLandmarker.create_from_options(opts)
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_FRAMES, int(t0*fps)); f=int(t0*fps); res=[]
while f <= int(t1*fps):
    ok, img = cap.read()
    if not ok: break
    H,W = img.shape[:2]
    r = lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)), int(f*1000/fps))
    if r.hand_landmarks:
        p = r.hand_landmarks[0]
        pts = np.array([[q.x*W,q.y*H] for q in p])
        palm = pts[[0,5,9,13,17]].mean(0)       # palm center
        span = np.linalg.norm(pts[5]-pts[17])   # knuckle width
        top = pts[:,1].min()                    # highest finger point
        res.append({"f":f,"x":float(palm[0]),"y":float(palm[1]),"span":float(span),"top":float(top)})
    else: res.append({"f":f,"x":None})
    f+=1
json.dump({"fps":fps,"W":W,"H":H,"frames":res},open(out,"w"))
n=sum(1 for r in res if r["x"] is not None); print("detected",n,"of",len(res))
for r in res[::30]: print(r)
