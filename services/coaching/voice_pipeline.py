import time
import streamlit as st
class Voicepipeline:
    def __init__(self,llm,tts):
        self.llm=llm
        self.tts=tts
        self.last_spoken_at=0

    def _find_form_issue(self,exercise,metrics):
        if "issue" in metrics:
            return metrics["issue"]

        if exercise == "Squats":
            depth=metrics.get("depth_status","")
            back_angle=metrics.get("back_angle",180)

            if depth=="TOO HIGH":
                return "The user's squat is not deep enough-knees are not bending sufficiently"

            if isinstance(back_angle,(int,float)) and back_angle<130:
                return "The user's is leaning too far forward during the squat" 

        elif exercise =="Push-ups":
            aligment=metrics.get("body_aligment","")
            hip_status=metrics.get("hip_status","")

            if aligment =="Poor Form":
                return "the user's body is not straight dutring the push-up"

            if hip_status =="SAGGING":
                return "The user's hips are sagging  doem during the push up"

            if hip_status =="Picked up":
                return "the user's hips are too high -lower them to from a straight line"

        elif exercise =="Bicep Curls (Dumbbell)":
            swing=metrics.get("swing_status","")
            shoulder=metrics.get("shoulder_status","")

            if swing =="SWINGING":
                return "the user is swing ing their torso during the curl-keep the body still"

            if shoulder =="Elbow DRIFTING":
                return " The user's elbow is drifting away from their side during the curl"

        elif exercise =="Shoulder Press":
            back_arch=metrics.get("back_arch_status","")
            extension=metrics.get("extension_Status","")

            if back_arch == "Excessive Arch":
                return "The suer's is arching theri lower back excessively during the press"

            if back_arch =="slight Arch":
                return "slight back arch detected-encourange the user to brace theri core"

        elif exercise == "Lunges":
            balance = metrics.get("balance_status","")

            if balance =="OFF BALANCE":
                return "Thse user is losing during the lunges-feet should be hip-width apart."

        return None 


    def process_event(self,event,exercise,metrics):
        issue=self._find_form_issue(exercise,metrics)

        now=time.time()

        is_major_issue=event in ["workout_started","set_completed","workout_completed"]

        if not is_major_issue:
            if not issue:
                return None

            if now-self.last_spoken_at <5:
                return None

        text=self.llm.give_feedback(event,issue)
        voice=self.tts.speak(text)

        self.last_spoken_at=now
        return voice, text

    def autoplay_audio(audio_bytes):
        if not audio_bytes:
            return 
        st.markdown("<style>[data-testid='stAudio'] {display: none;}</style>", unsafe_allow_html=True)
    
        st.audio(audio_bytes, format="audio/mp3", autoplay=True)
