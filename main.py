from server import create_app
from controls import MotorController, ServoController
from npk import NPKSensor
from gps import GPS
import cv2

if __name__ == "__main__":
    print("[MAIN] Starting NPK Rover...")

    # ---- Initialize hardware ----
    motor = MotorController()
    servo = ServoController()
    npk = NPKSensor()
    gps = GPS()
    camera = cv2.VideoCapture(0)

    # ---- Create Flask app with hardware ----
    app = create_app(motor, servo, npk, gps, camera)

    print("[MAIN] Rover ready! Flask server running at http://0.0.0.0:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
