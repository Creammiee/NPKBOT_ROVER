import serial
import pynmea2

class GPS:
    def __init__(self, port="/dev/serial0", baudrate=9600, timeout=1):
        """
        GPS over UART (RX/TX pins).
        - port: usually /dev/serial0 (Pi UART alias) or /dev/ttyAMA0
        - baudrate: 9600 for most GPS modules
        """
        try:
            self.ser = serial.Serial(port, baudrate=baudrate, timeout=timeout)
            print("[GPS] Connected to module on", port)
        except Exception as e:
            print(f"[GPS] Failed to connect: {e}")
            self.ser = None

    def get_location(self):
        """
        Reads NMEA sentences and returns (lat, lon).
        If GPS not ready, returns (None, None).
        """
        if not self.ser:
            return None, None

        try:
            line = self.ser.readline().decode('ascii', errors='replace').strip()
            if line.startswith("$GPGGA") or line.startswith("$GPRMC"):
                msg = pynmea2.parse(line)

                if hasattr(msg, 'latitude') and hasattr(msg, 'longitude'):
                    lat = msg.latitude
                    lon = msg.longitude
                    return lat, lon
        except Exception as e:
            print(f"[GPS] Parse error: {e}")

        return None, None
