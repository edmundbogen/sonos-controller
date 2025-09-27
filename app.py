from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import soco
import logging

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SonosController:
    def __init__(self):
        self.speakers = {}
        self.discover_speakers()

    def discover_speakers(self):
        """Discover all Sonos speakers on the network"""
        try:
            devices = soco.discover()
            if devices:
                for device in devices:
                    self.speakers[device.player_name] = device
                    logger.info(f"Found speaker: {device.player_name} at {device.ip_address}")
            else:
                logger.warning("No Sonos speakers found")
        except Exception as e:
            logger.error(f"Error discovering speakers: {e}")

    def get_speaker_status(self, speaker_name):
        """Get current status of a speaker"""
        if speaker_name not in self.speakers:
            return {"error": "Speaker not found"}

        speaker = self.speakers[speaker_name]
        try:
            track_info = speaker.get_current_track_info()
            transport_info = speaker.get_current_transport_info()

            return {
                "name": speaker_name,
                "volume": speaker.volume,
                "muted": speaker.mute,
                "state": transport_info['current_transport_state'],
                "track": track_info.get('title', 'No track'),
                "artist": track_info.get('artist', 'Unknown'),
                "album": track_info.get('album', 'Unknown'),
                "position": track_info.get('position', '0:00'),
                "duration": track_info.get('duration', '0:00')
            }
        except Exception as e:
            return {"error": str(e)}

# Initialize controller
controller = SonosController()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/speakers')
def get_speakers():
    """Get list of all discovered speakers"""
    return jsonify(list(controller.speakers.keys()))

@app.route('/api/speaker/<speaker_name>/status')
def get_status(speaker_name):
    """Get status of specific speaker"""
    status = controller.get_speaker_status(speaker_name)
    return jsonify(status)

@app.route('/api/speaker/<speaker_name>/play', methods=['POST'])
def play(speaker_name):
    """Play music on speaker"""
    if speaker_name in controller.speakers:
        try:
            controller.speakers[speaker_name].play()
            return jsonify({"success": True})
        except Exception as e:
            return jsonify({"error": str(e)})
    return jsonify({"error": "Speaker not found"})

@app.route('/api/speaker/<speaker_name>/pause', methods=['POST'])
def pause(speaker_name):
    """Pause music on speaker"""
    if speaker_name in controller.speakers:
        try:
            controller.speakers[speaker_name].pause()
            return jsonify({"success": True})
        except Exception as e:
            return jsonify({"error": str(e)})
    return jsonify({"error": "Speaker not found"})

@app.route('/api/speaker/<speaker_name>/volume', methods=['POST'])
def set_volume(speaker_name):
    """Set volume on speaker"""
    if speaker_name in controller.speakers:
        try:
            volume = int(request.json.get('volume', 50))
            volume = max(0, min(100, volume))  # Clamp between 0-100
            controller.speakers[speaker_name].volume = volume
            return jsonify({"success": True, "volume": volume})
        except Exception as e:
            return jsonify({"error": str(e)})
    return jsonify({"error": "Speaker not found"})

@app.route('/api/speaker/<speaker_name>/mute', methods=['POST'])
def toggle_mute(speaker_name):
    """Toggle mute on speaker"""
    if speaker_name in controller.speakers:
        try:
            speaker = controller.speakers[speaker_name]
            speaker.mute = not speaker.mute
            return jsonify({"success": True, "muted": speaker.mute})
        except Exception as e:
            return jsonify({"error": str(e)})
    return jsonify({"error": "Speaker not found"})

@app.route('/api/discover', methods=['POST'])
def rediscover():
    """Rediscover speakers"""
    controller.discover_speakers()
    return jsonify({"success": True, "speakers": list(controller.speakers.keys())})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)