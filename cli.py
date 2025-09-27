#!/usr/bin/env python3
"""
Command-line Sonos controller
Usage: python cli.py [command] [speaker] [options]
"""

import sys
import soco
import argparse

def discover_speakers():
    """Discover and list all Sonos speakers"""
    print("Discovering Sonos speakers...")
    devices = soco.discover()

    if not devices:
        print("No Sonos speakers found on the network")
        return {}

    speakers = {}
    for device in devices:
        speakers[device.player_name] = device
        print(f"Found: {device.player_name} ({device.ip_address})")

    return speakers

def main():
    parser = argparse.ArgumentParser(description="Control Sonos speakers")
    parser.add_argument('command', choices=['list', 'play', 'pause', 'volume', 'status', 'mute'],
                       help='Command to execute')
    parser.add_argument('speaker', nargs='?', help='Speaker name')
    parser.add_argument('--volume', type=int, help='Volume level (0-100)')

    args = parser.parse_args()

    speakers = discover_speakers()

    if args.command == 'list':
        return

    if not args.speaker:
        print("Please specify a speaker name")
        print("Available speakers:", list(speakers.keys()))
        return

    if args.speaker not in speakers:
        print(f"Speaker '{args.speaker}' not found")
        print("Available speakers:", list(speakers.keys()))
        return

    speaker = speakers[args.speaker]

    try:
        if args.command == 'play':
            speaker.play()
            print(f"Playing on {args.speaker}")

        elif args.command == 'pause':
            speaker.pause()
            print(f"Paused {args.speaker}")

        elif args.command == 'volume':
            if args.volume is not None:
                speaker.volume = max(0, min(100, args.volume))
                print(f"Set volume to {speaker.volume}% on {args.speaker}")
            else:
                print(f"Current volume on {args.speaker}: {speaker.volume}%")

        elif args.command == 'mute':
            speaker.mute = not speaker.mute
            status = "muted" if speaker.mute else "unmuted"
            print(f"{args.speaker} is now {status}")

        elif args.command == 'status':
            track_info = speaker.get_current_track_info()
            transport_info = speaker.get_current_transport_info()

            print(f"\n--- {args.speaker} Status ---")
            print(f"State: {transport_info['current_transport_state']}")
            print(f"Volume: {speaker.volume}% {'(muted)' if speaker.mute else ''}")
            print(f"Track: {track_info.get('title', 'No track')}")
            print(f"Artist: {track_info.get('artist', 'Unknown')}")
            print(f"Album: {track_info.get('album', 'Unknown')}")
            print(f"Position: {track_info.get('position', '0:00')} / {track_info.get('duration', '0:00')}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()