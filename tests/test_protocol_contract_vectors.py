"""Contract tests (Issue #26): SES-090 wire format pinned by literal known-answer vectors.

Why this file exists (coverage gap, see ``tests/test_message_integrity.py``): the existing
layout test compares ``src`` with a payload builder written *in the test*. If the layout, the
context strings or the field order drifted in ``src`` and in that builder together, nothing
would fail. Here every expectation is a literal value (hex or string) that was produced by a
separate script using only ``hashlib``, ``base64`` and ``cryptography``, never ``src``.

A failure in this file means the SES-090 wire format changed. That is a compatibility break
and a protocol decision (YELLOW zone in AGENTS.md), not something to fix by editing a vector.

Specified layout (sessions/SES-090/SES-090_SPEC_AND_DECISIONS.md, section 2):

    "P2P60-24-MSG-V1"(15) || session_id(32) || sender(32) || recipient(32)
    || seq(8, big-endian) || len(text_utf8)(4, big-endian) || text_utf8

    session_id = SHA-256("P2P60-24-SESSION-V1" || client_id || server_id
                         || client_challenge || server_challenge)

Not covered on purpose: sequence/window semantics beyond the boundary values below, the
handshake message formats, encryption, key lifecycle. "T-B8" is referenced by Issue #26 but
does not occur anywhere in the repository at the baseline, so no vector is named after it.
"""

from __future__ import annotations

import pytest
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

from src.p2p import protocol

# --- fixed inputs ---------------------------------------------------------------------

CLIENT_KEY = Ed25519PrivateKey.from_private_bytes(bytes(range(0, 32)))
CLIENT_PUBLIC_KEY = bytes.fromhex(
    "03a107bff3ce10be1d70dd18e74bc09967e4d6309ba50d5f1ddc8664125531b8"
)
SERVER_PUBLIC_KEY = bytes.fromhex(
    "29acbae141bccaf0b22e1a94d34d0bc7361e526d0bfe12c89794bc9322966dd7"
)
CLIENT_ID = "56475aa75463474c0285df5dbf2bcab73da651358839e9b77481b2eab107708c"
SERVER_ID = "24f6ed6acbfe1009c030d7ca567c33ca4830911498236b5561a6c82abec5de28"
CLIENT_CHALLENGE = bytes([0x11]) * 32
SERVER_CHALLENGE = bytes([0x21]) * 32
SESSION_ID = bytes.fromhex("8f283cdf66417405995a41a59e57dd16fa94bfe8220f2051d65d4f710ce531f2")

AUTH_PAYLOAD_V2 = bytes.fromhex(
    "50325036302d32342d4944454e544954592d563256475aa75463474c0285df5dbf2bcab73da6513588"
    "39e9b77481b2eab107708c24f6ed6acbfe1009c030d7ca567c33ca4830911498236b5561a6c82abec5"
    "de282121212121212121212121212121212121212121212121212121212121212121"
)

# name -> (seq, text, payload_hex, signature_hex, frame_line)
VECTORS = {
    "abc": (
        1,
        "abc",
        "50325036302d32342d4d53472d56318f283cdf66417405995a41a59e57dd16fa94bfe8220f2051d65"
        "d4f710ce531f256475aa75463474c0285df5dbf2bcab73da651358839e9b77481b2eab107708c24f6"
        "ed6acbfe1009c030d7ca567c33ca4830911498236b5561a6c82abec5de28000000000000000100000"
        "003616263",
        "0116e5198db6c9d3fb4c3a333a4d5f757d1d8e9be5dc3cda5de7b972e497b98f"
        "1d4e50816c20689ac5ef386130f2aa1f2e285e20d1caa209465df81cac9d3308",
        "MSG 1 ARblGY22ydP7TDozOk1fdX0djpvl3DzaXee5cuSXuY8dTlCBbCBomsXvOGEw8qofLiheINHKoglG"
        "XfgcrJ0zCA== abc",
    ),
    "empty": (
        1,
        "",
        "50325036302d32342d4d53472d56318f283cdf66417405995a41a59e57dd16fa94bfe8220f2051d65"
        "d4f710ce531f256475aa75463474c0285df5dbf2bcab73da651358839e9b77481b2eab107708c24f6"
        "ed6acbfe1009c030d7ca567c33ca4830911498236b5561a6c82abec5de28000000000000000100000"
        "000",
        "90a5e6f95acb0268bda17738fb2e65756a7ac083a61371b97b1d97e09dd35407"
        "5dd1bacef8666d065c14b2f3c782f23c83ba3857d6e17c799fa1d1dea0399503",
        "MSG 1 kKXm+VrLAmi9oXc4+y5ldWp6wIOmE3G5ex2X4J3TVAdd0brO+GZtBlwUsvPHgvI8g7o4V9bhfHmf"
        "odHeoDmVAw== ",
    ),
    "utf8_max_seq": (
        2**63 - 1,
        "zażółć gęślą jaźń",
        "50325036302d32342d4d53472d56318f283cdf66417405995a41a59e57dd16fa94bfe8220f2051d65"
        "d4f710ce531f256475aa75463474c0285df5dbf2bcab73da651358839e9b77481b2eab107708c24f6"
        "ed6acbfe1009c030d7ca567c33ca4830911498236b5561a6c82abec5de287fffffffffffffff0000"
        "001a7a61c5bcc3b3c582c4872067c499c59b6cc485206a61c5bac584",
        "0c62b8ce0b224375cfb5c77984c802cc16e7a7ceb7dc7d190a9e1eccc52150b0"
        "1e7defb149b3c45b7b21f228026b90aa100a1063a26fdad9d64701a05b9f820e",
        "MSG 9223372036854775807 DGK4zgsiQ3XPtcd5hMgCzBbnp8633H0ZCp4ezMUhULAefe+xSbPEW3sh8i"
        "gCa5CqEAoQY6Jv2tnWRwGgW5+CDg== zażółć gęślą jaźń",
    ),
    "spaces": (
        2,
        "a  b ",
        "50325036302d32342d4d53472d56318f283cdf66417405995a41a59e57dd16fa94bfe8220f2051d65"
        "d4f710ce531f256475aa75463474c0285df5dbf2bcab73da651358839e9b77481b2eab107708c24f6"
        "ed6acbfe1009c030d7ca567c33ca4830911498236b5561a6c82abec5de28000000000000000200000"
        "0056120206220",
        "8092ce44a1c63b149256020c146619820ffe5174a09e07a6c8c6e32536ed2980"
        "ef9467a9acf8c9dd8a320690152d041bcbc5d0b272d1a9aaa6d8156cff946709",
        "MSG 2 gJLORKHGOxSSVgIMFGYZgg/+UXSgngemyMbjJTbtKYDvlGeprPjJ3YoyBpAVLQQby8XQsnLRqaqm"
        "2BVs/5RnCQ== a  b ",
    ),
}
VECTOR_IDS = list(VECTORS)

# Fixed width of everything before the text: context 15 + session 32 + sender 32 +
# recipient 32 + seq 8 + length 4.
FIXED_PREFIX_SIZE = 15 + 32 + 32 + 32 + 8 + 4


# --- constants and identities ----------------------------------------------------------


def test_protocol_context_strings_are_pinned():
    # Changing any of these silently breaks interoperability or cross-protocol separation.
    assert protocol.PROTOCOL_CONTEXT == b"P2P60-24-IDENTITY-V2"
    assert protocol.SESSION_CONTEXT == b"P2P60-24-SESSION-V1"
    assert protocol.MESSAGE_CONTEXT == b"P2P60-24-MSG-V1"
    assert len({protocol.PROTOCOL_CONTEXT, protocol.SESSION_CONTEXT, protocol.MESSAGE_CONTEXT}) == 3


def test_fixed_node_identities_match_literal_vectors():
    assert protocol.node_id_from_public_key(CLIENT_PUBLIC_KEY) == CLIENT_ID
    assert protocol.node_id_from_public_key(SERVER_PUBLIC_KEY) == SERVER_ID
    assert (
        CLIENT_KEY.public_key().public_bytes_raw() == CLIENT_PUBLIC_KEY
    ), "the fixed client seed must still derive the pinned public key"


# --- handshake and session vectors -----------------------------------------------------


def test_handshake_auth_payload_matches_literal_v2_vector():
    payload = protocol.auth_payload(CLIENT_ID, SERVER_ID, SERVER_CHALLENGE)
    assert payload == AUTH_PAYLOAD_V2
    assert payload.startswith(b"P2P60-24-IDENTITY-V2")
    assert len(payload) == 20 + 32 + 32 + 32


def test_session_id_matches_literal_vector():
    assert (
        protocol.session_id(CLIENT_ID, SERVER_ID, CLIENT_CHALLENGE, SERVER_CHALLENGE)
        == SESSION_ID
    )


def test_session_id_is_not_symmetric_in_roles_or_challenges():
    # Swapping client/server roles or the two challenges must give a different session id.
    swapped_roles = protocol.session_id(SERVER_ID, CLIENT_ID, CLIENT_CHALLENGE, SERVER_CHALLENGE)
    swapped_challenges = protocol.session_id(
        CLIENT_ID, SERVER_ID, SERVER_CHALLENGE, CLIENT_CHALLENGE
    )
    assert len({SESSION_ID, swapped_roles, swapped_challenges}) == 3


# --- message payload, signature and frame vectors ---------------------------------------


@pytest.mark.parametrize("name", VECTOR_IDS)
def test_message_payload_matches_literal_vector(name):
    seq, text, payload_hex, _signature_hex, _frame = VECTORS[name]
    payload = protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, seq, text)
    assert payload == bytes.fromhex(payload_hex)
    # Independent structural assertions on the literal itself, not only equality.
    data = text.encode("utf-8")
    assert len(payload) == FIXED_PREFIX_SIZE + len(data)
    assert payload[:15] == b"P2P60-24-MSG-V1"
    assert payload[15:47] == SESSION_ID
    assert payload[47:79] == bytes.fromhex(CLIENT_ID)
    assert payload[79:111] == bytes.fromhex(SERVER_ID)
    assert payload[111:119] == seq.to_bytes(8, "big")
    assert payload[119:123] == len(data).to_bytes(4, "big")
    assert payload[123:] == data


@pytest.mark.parametrize("name", VECTOR_IDS)
def test_signature_over_payload_matches_literal_vector(name):
    seq, text, payload_hex, signature_hex, _frame = VECTORS[name]
    payload = bytes.fromhex(payload_hex)
    signature = bytes.fromhex(signature_hex)
    # Ed25519 is deterministic, so the signature itself is a fixed vector.
    assert CLIENT_KEY.sign(payload) == signature
    # And it verifies under the pinned public key, independently of the receiver code.
    Ed25519PublicKey.from_public_bytes(CLIENT_PUBLIC_KEY).verify(signature, payload)


@pytest.mark.parametrize("name", VECTOR_IDS)
def test_frame_line_matches_literal_vector_in_both_directions(name):
    seq, text, _payload_hex, signature_hex, frame = VECTORS[name]
    signature = bytes.fromhex(signature_hex)
    assert protocol.msg(seq, signature, text) == frame
    assert protocol.parse_msg(frame) == (seq, signature, text)


@pytest.mark.parametrize("name", ["abc", "empty"])
def test_receiver_accepts_literal_frame_for_sequence_one(name):
    _seq, text, _payload, _signature, frame = VECTORS[name]
    receiver = protocol.MessageReceiver(SESSION_ID, CLIENT_ID, CLIENT_PUBLIC_KEY, SERVER_ID)
    assert receiver.accept(frame) == text


@pytest.mark.parametrize("name", ["utf8_max_seq", "spaces"])
def test_literal_frame_with_unexpected_sequence_is_rejected_for_sequence_not_signature(name):
    # These frames are validly signed but carry sequence != 1: the failure must be the
    # sequence check, which also proves the signature over the pinned layout verified first.
    _seq, _text, _payload, _signature, frame = VECTORS[name]
    receiver = protocol.MessageReceiver(SESSION_ID, CLIENT_ID, CLIENT_PUBLIC_KEY, SERVER_ID)
    with pytest.raises(ValueError) as rejected:
        receiver.accept(frame)
    assert str(rejected.value) == protocol.BAD_SEQUENCE


def test_text_is_everything_after_the_third_space_including_trailing_and_double_spaces():
    seq, signature, text = protocol.parse_msg(VECTORS["spaces"][4])
    assert (seq, text) == (2, "a  b ")
    assert protocol.parse_msg(VECTORS["empty"][4])[2] == ""


# --- boundaries of the pinned encoding ---------------------------------------------------


def test_sequence_boundaries_of_the_frame_encoding():
    signature = bytes.fromhex(VECTORS["abc"][3])
    assert protocol.msg(2**63 - 1, signature, "x").startswith("MSG 9223372036854775807 ")
    for bad in (0, -1, 2**63):
        with pytest.raises(ValueError):
            protocol.msg(bad, signature, "x")
    maximum = protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, 2**63 - 1, "")
    assert maximum[111:119] == b"\x7f\xff\xff\xff\xff\xff\xff\xff"
    with pytest.raises(ValueError):
        protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, 2**63, "")
    with pytest.raises(ValueError):
        protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, 0, "")


def test_payload_changes_when_any_single_field_changes():
    # Every field participates in the signed bytes: flipping one input changes the payload.
    base = protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, 1, "abc")
    other_session = bytes(SESSION_ID[:-1]) + bytes([SESSION_ID[-1] ^ 1])
    variants = [
        protocol.message_payload(other_session, CLIENT_ID, SERVER_ID, 1, "abc"),
        protocol.message_payload(SESSION_ID, SERVER_ID, SERVER_ID, 1, "abc"),
        protocol.message_payload(SESSION_ID, CLIENT_ID, CLIENT_ID, 1, "abc"),
        protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, 2, "abc"),
        protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, 1, "abd"),
        protocol.message_payload(SESSION_ID, CLIENT_ID, SERVER_ID, 1, "abc "),
    ]
    assert all(variant != base for variant in variants)
    assert len({base, *variants}) == len(variants) + 1


def test_a_signature_for_one_vector_does_not_verify_for_another():
    # Guards against vectors that are accidentally interchangeable (e.g. a constant payload).
    verifier = Ed25519PublicKey.from_public_bytes(CLIENT_PUBLIC_KEY)
    abc_signature = bytes.fromhex(VECTORS["abc"][3])
    for other in ("empty", "utf8_max_seq", "spaces"):
        with pytest.raises(InvalidSignature):
            verifier.verify(abc_signature, bytes.fromhex(VECTORS[other][2]))
