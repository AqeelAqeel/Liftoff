import modal, subprocess
app = modal.App("skydive-desktop-test")
image = (
    modal.Image.from_registry("python:3.11-slim-bookworm")
    .apt_install("xvfb", "xfce4", "dbus-x11", "fonts-dejavu-core",
                 "xdotool", "scrot", "x11vnc", "novnc", "websockify",
                 "mousepad", "xfce4-terminal", "firefox-esr")
    .run_commands("useradd --create-home agent")
)

START = """set -euo pipefail
cd ~
Xvfb "$DISPLAY" -screen 0 1024x768x24 -ac -nolisten tcp &
until [ -S /tmp/.X11-unix/X0 ]; do sleep 0.1; done
dbus-launch --exit-with-session startxfce4 &
until xdotool search --onlyvisible --class xfdesktop >/dev/null 2>&1; do sleep 0.5; done
x11vnc -display "$DISPLAY" -forever -shared -nopw -localhost -rfbport 5900 -quiet &
exec websockify --web /usr/share/novnc 8080 localhost:5900
"""

@app.local_entrypoint()
def main():
    sandbox = modal.Sandbox.create(
        "runuser", "-u", "agent", "--", "bash", "-c", START,
        app=app, image=image, env={"DISPLAY": ":0"},
        cpu=2, memory=4096, gpu="RTX-PRO-6000", timeout=30 * 60,
    )
    try:
        credentials = sandbox.create_connect_token()
        url = (f"{credentials.url}/vnc.html?autoconnect=1&resize=scale"
               f"&_modal_connect_token={credentials.token}")
        subprocess.run(["pbcopy"], input=url, text=True, check=True)
        print("Private desktop link copied. Paste it in a browser privately.")
        input("Press Enter to terminate the sandbox.")
    finally:
        sandbox.terminate()
