from flask import Flask, Response

app = Flask(__name__)

@app.route("/voice", methods=["POST"])
def voice():
    twiml = """
    <Response>
      <Start>
        <Stream url="wss://4skale.com/media"/>
      </Start>
      <Say voice="alice">Hello, your audio stream has started!</Say>
    </Response>
    """
    return Response(twiml, mimetype="text/xml")
