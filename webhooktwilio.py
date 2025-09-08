from flask import Flask, Response

app = Flask(__name__)

@app.route("/voice", methods=["POST"])
def voice():
    twiml = """<?xml version="1.0" encoding="UTF-8"?>
<Response>
  <Start>
    <Stream url="wss://4skale.com/media"/>
  </Start>
  <Say voice="alice">Bạn đã kết nối. Hãy nói đi!</Say>
  <Redirect>/voice</Redirect>
</Response>"""
    return Response(twiml, mimetype="text/xml")

if __name__ == "__main__":
    # Dev mode: public port 5000 (chạy trực tiếp)
    app.run(host="0.0.0.0", port=5099)
