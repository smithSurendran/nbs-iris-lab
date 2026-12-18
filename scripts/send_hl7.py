#!/usr/bin/env python3
"""Send a synthetic HL7 v2.5.1 ADT message to IRIS over MLLP and check the ACK.

Usage examples:
    python3 scripts/send_hl7.py --control-id MSG1001
    python3 scripts/send_hl7.py --event A08 --control-id UPD001
    python3 scripts/send_hl7.py --patient-id "" --control-id INVALID001

Synthetic test data only. Never point this at a real interface.
"""

import argparse
import socket
import uuid
from datetime import datetime

# MLLP framing: <VT> message <FS><CR>
START_BLOCK = b"\x0b"
END_BLOCK = b"\x1c\x0d"

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 5000


def build_message(control_id, event, patient_id):
    """Build a synthetic ADT^A04 or ADT^A08 message (both use the ADT_A01 structure)."""
    now = datetime.now().strftime("%Y%m%d%H%M%S")

    segments = [
        f"MSH|^~\\&|DEMOEHR|HOSPITAL_A|NBS|STATE_LAB|{now}||"
        f"ADT^{event}^ADT_A01|{control_id}|T|2.5.1",
        f"EVN|{event}|{now}",
        f"PID|1||{patient_id}^^^HOSPITAL_A^MR||DOE^BABY||20261201|F",
        "PV1|1|O",
    ]

    # HL7 v2 segments are separated by carriage returns, not newlines
    return "\r".join(segments) + "\r"


def send_message(message, host=DEFAULT_HOST, port=DEFAULT_PORT):
    """Send one MLLP-framed message and return the unframed ACK text."""
    framed = START_BLOCK + message.encode("utf-8") + END_BLOCK

    with socket.create_connection((host, port), timeout=10) as sock:
        sock.settimeout(10)
        sock.sendall(framed)

        response = bytearray()

        while END_BLOCK not in response:
            chunk = sock.recv(4096)

            if not chunk:
                raise ConnectionError(
                    "Connection closed before complete ACK"
                )

            response.extend(chunk)

    start = response.index(START_BLOCK) + 1
    end = response.index(END_BLOCK, start)

    return response[start:end].decode("utf-8", errors="replace")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--event",
        choices=["A04", "A08"],
        default="A04"
    )

    parser.add_argument(
        "--patient-id",
        default="MRN1001"
    )

    parser.add_argument("--control-id")

    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)

    args = parser.parse_args()

    control_id = (
        args.control_id
        or "MSG" + uuid.uuid4().hex[:12]
    )

    message = build_message(
        control_id,
        args.event,
        args.patient_id
    )

    print("SENDING MESSAGE:")
    print(message.replace("\r", "\n"))

    ack = send_message(message, args.host, args.port)

    print("\nRECEIVED ACK:")
    print(ack.replace("\r", "\n"))

    msa_found = False

    for segment in ack.split("\r"):
        if segment.startswith("MSA|"):
            msa_found = True
            fields = segment.split("|")

            print("ACK code:", fields[1])
            print("Original control ID:", fields[2])

            if fields[2] != control_id:
                raise RuntimeError(
                    "ACK control ID does not match"
                )

    if not msa_found:
        raise RuntimeError("ACK has no MSA segment")


if __name__ == "__main__":
    main()
