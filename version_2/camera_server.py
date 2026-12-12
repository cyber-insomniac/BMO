import os, socket, sys, time
from pathlib import Path
from picamera2 import Picamera2

SOCK = "/tmp/bmo_camera.sock"
PHOTO_DIR = Path(sys.argv[1])
PHOTO_DIR.mkdir(parents=True, exist_ok=True)

cam = Picamera2()
cam.configure(cam.create_still_configuration())
running = False

def start():
    global running
    if running:
        return "ok"
    cam.start()
    if "AfMode" in cam.camera_controls:
        from libcamera import controls
        cam.set_controls({"AfMode": controls.AfModeEnum.Continuous})
    time.sleep(1.5)                      # let exposure and focus settle
    running = True
    return "ok"

def stop():
    global running
    if running:
        cam.stop()
        running = False
    return "ok"

def photo(name):
    if not running:
        return "error: camera is off"
    cam.capture_file(str(PHOTO_DIR / Path(name).name))     # file name only, no folders
    return "ok"

start()                                  # on by default, as you wanted

try:
    os.unlink(SOCK)
except FileNotFoundError:
    pass
server = socket.socket(socket.AF_UNIX)
server.bind(SOCK)
os.chmod(SOCK, 0o600)
server.listen(1)

while True:
    conn, _ = server.accept()
    with conn:
        cmd, _, arg = conn.recv(4096).decode().strip().partition(" ")
        try:
            if cmd == "start":
                reply = start()
            elif cmd == "stop":
                reply = stop()
            elif cmd == "photo":
                reply = photo(arg)
            elif cmd == "status":
                reply = "on" if running else "off"
            elif cmd == "quit":
                conn.sendall(b"ok")
                break
            else:
                reply = "error: unknown command"
        except Exception as e:
            reply = f"error: {e}"
        conn.sendall(reply.encode())

cam.close()
os.unlink(SOCK)
