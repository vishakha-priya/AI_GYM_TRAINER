from streamlit_webrtc import VideoProcessorBase
import threading
import os
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from detectors.shoulder_press import ShoulderPressDetector
from detectors.squat import SquatDectector
from detectors.biceps_curl import BicepCurlDetector
from detectors.lunges import LungesDetector
from detectors.pushup import PushUpDetector

class VideoProcessorClass(VideoProcessorBase):
    def __init__(self):
        self._lock=threading.Lock()
        self._latest_metrics=None
        self._exercise_type="Squats"

        model_path=os.path.join(os.getcwd(),"ml_models","pose_landmarker_full.task")
        base_option=python.BaseOptions(model_path=model_path)

        options=vision.PoseLandmarkerOptions(
            base_option=base_option,
            running_mode=vision.RunningMode.VIDEO,
            min_pose_detection_confidence=0.7,
            min_pose_presence_confidence=0.7,
            min_tracking_confidence=0.7,
            output_segmentation_masks=False
        )

        self._landmarkser=vision.PoseLandmrker.create_from_options(options)

        self._detectors{
            "Squats":SquatDectector(),
            "Push-ups":PushUpDetector(),
            "Bicep Curls (Dumbell)":BicepCurlDetector(),
            "Shoulder Press":SquatDectector(),
            "Lunges":LungesDetector(),
        }

        self._frame_timestamps_ms=0

    def set_latest_metrics(self,metrics):
        with self._lock:
            self._latest_metrics=metrics.copy()

    def get_latest_metrics(self):
        with self._lock:
            return None if self._latest_metrics is None else self._latest_metrics.copy()

    def set_exercise(self,exercise_type):
        with self._lock:
            self._exercise_type=exercise_type

    def get_exercise(self):
        with self._lock:
            return self._exercise_type

    def _draw_skeleton(self,img,landmarks):
        b,w=img.shape[:2]

        for start_idx,end_idx in P


