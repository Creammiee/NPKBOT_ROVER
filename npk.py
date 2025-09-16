import minimalmodbus
import smbus2

class NPKSensor:
    def __init__(self, port="/dev/ttyUSB0", addr=1, ads_addr=0x48):
        print("[NPK] Initialized")
        try:
            self.instrument = minimalmodbus.Instrument(port, addr)
            self.instrument.serial.baudrate = 9600
        except Exception as e:
            print(f"[NPK] RS485 init failed: {e}")
            self.instrument = None

        try:
            self.ads = smbus2.SMBus(1)
            self.ads_addr = ads_addr
        except Exception as e:
            print(f"[NPK] ADS1115 init failed: {e}")
            self.ads = None

    def read(self):
        try:
            if self.instrument:
                n = self.instrument.read_register(1, 0)  # Nitrogen
                p = self.instrument.read_register(2, 0)  # Phosphorus
                k = self.instrument.read_register(3, 0)  # Potassium
                return {"N": n, "P": p, "K": k}
        except Exception as e:
            print(f"[NPK] Error reading RS485: {e}")

        return {"N": None, "P": None, "K": None}
