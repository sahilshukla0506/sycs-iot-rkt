from flask import Flask, render_template_string, redirect, url_for
import RPi.GPIO as GPIO

app = Flask(__name__)

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

LED_PINS = {
    "led1": 17,
    "led2": 27,
    "led3": 22,
}

for pin in LED_PINS.values():
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, GPIO.LOW)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Raspberry Pi LED Control</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            text-align: center;
            margin-top: 40px;
            background-color: #f4f4f4;
        }
        .container {
            width: 60%;
            margin: auto;
            padding: 20px;
            background: white;
            border-radius: 10px;
            box-shadow: 0px 0px 10px gray;
        }
        h1 { color: #333; }
        .led-box {
            margin: 20px;
            padding: 15px;
            border: 1px solid #ccc;
            border-radius: 8px;
        }
        button {
            padding: 10px 20px;
            margin: 5px;
            font-size: 16px;
            cursor: pointer;
        }
        .status {
            font-weight: bold;
            margin-top: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Web Trigger - Control GPIO from Web Server</h1>
        {% for led, state in states.items() %}
        <div class="led-box">
            <h2>{{ led.upper() }}</h2>
            <a href="/on/{{ led }}"><button>ON</button></a>
            <a href="/off/{{ led }}"><button>OFF</button></a>
            <div class="status">Status: {{ state }}</div>
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""


def get_led_states():
    states = {}
    for led, pin in LED_PINS.items():
        states[led] = "ON" if GPIO.input(pin) else "OFF"
    return states


@app.route("/")
def index():
    return render_template_string(HTML_PAGE, states=get_led_states())


@app.route("/on/<led>")
def led_on(led):
    if led in LED_PINS:
        GPIO.output(LED_PINS[led], GPIO.HIGH)
    return redirect(url_for("index"))


@app.route("/off/<led>")
def led_off(led):
    if led in LED_PINS:
        GPIO.output(LED_PINS[led], GPIO.LOW)
    return redirect(url_for("index"))


if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0", port=5000, debug=False)
    finally:
        GPIO.cleanup()
