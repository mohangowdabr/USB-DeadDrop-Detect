import wmi
import time

c = wmi.WMI()

print("USB DeadDrop Detection Started...")
print("Waiting for USB events...\n")

previous_devices = set()

while True:
    current_devices = set()

    for device in c.Win32_USBHub():
        current_devices.add(device.DeviceID)

    # Newly connected devices
    connected = current_devices - previous_devices

    # Removed devices
    removed = previous_devices - current_devices

    for device in connected:
        print(f"[CONNECTED] {device}")

    for device in removed:
        print(f"[REMOVED] {device}")

    previous_devices = current_devices.copy()

    time.sleep(3)