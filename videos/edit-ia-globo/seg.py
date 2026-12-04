import sys, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
src, model, outdir = sys.argv[1:4]
ranges=[(int(a),int(b)) for a,b in (r.split('-') for r in sys.argv[4].split(','))]
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=mpp.BaseOptions(model_asset_path=model), running_mode=vision.RunningMode.VIDEO, output_confidence_masks=True))
cap=cv2.VideoCapture(src); f=0
while True:
    ok,img=cap.read()
    if not ok: break
    if any(a<=f<=b for a,b in ranges):
        r=seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)),int(f*1000/30))
        bg=r.confidence_masks[0].numpy_view()
        m=np.clip((1-bg),0,1)
        cv2.imwrite(f"{outdir}/m_{f:04d}.png",(m*255).astype(np.uint8))
    f+=1
print("done",f)
