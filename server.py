from flask import Flask, Response, request, jsonify
import cv2
import time

def create_app(motor, servo, npk, gps, camera):
    app = Flask(__name__)

    # ---------------- CAMERA STREAM ----------------
    def gen_frames():
        while True:
            success, frame = camera.read()
            if not success:
                break
            else:
                ret, buffer = cv2.imencode('.jpg', frame)
                frame = buffer.tobytes()
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    @app.route('/video_feed')
    def video_feed():
        """Live camera feed for the app"""
        return Response(gen_frames(),
                        mimetype='multipart/x-mixed-replace; boundary=frame')

    # ---------------- CONTROL ENDPOINT ----------------
    @app.route('/control', methods=['POST'])
    def control():
        """
        Commands from app:
        forward, backward, left, right, stop, probe
        """
        data = request.json
        cmd = data.get("command", "")

        if cmd == "forward":
            motor.forward()
        elif cmd == "backward":
            motor.backward()
        elif cmd == "left":
            motor.left()
        elif cmd == "right":
            motor.right()
        elif cmd == "stop":
            motor.stop()
        elif cmd == "probe":
            return probe_mode()
        else:
            return jsonify({"status": "error", "msg": "Unknown command"}), 400

        return jsonify({"status": "ok", "command": cmd})

    # ---------------- PROBE MODE ----------------
    def probe_mode():
        print("[MODE] Probe mode activated")

        # Step 1: Lower probe
        servo.set_angle(0, 0)     # Servo 1 down
        time.sleep(1)

        # Step 2: Extend probe
        servo.set_angle(1, 90)    # Servo 2 extend actuator
        time.sleep(2)

        # Step 3: Collect data
        npk_data = npk.read()
        lat, lon = gps.get_location()

        # Step 4: Retract probe
        servo.set_angle(1, 0)     # Servo 2 retract
        time.sleep(1)

        # Step 5: Reset to neutral
        servo.set_angle(0, 90)    # Servo 1 back up
        time.sleep(1)

        return jsonify({
            "status": "ok",
            "npk": npk_data,
            "gps": {"lat": lat, "lon": lon}
        })

    # ---------------- STATUS ENDPOINT ----------------
    @app.route('/status', methods=['GET'])
    def status():
        """Return basic telemetry for the app"""
        lat, lon = gps.get_location()
        return jsonify({
            "status": "running",
            "gps": {"lat": lat, "lon": lon}
        })

    return app
