#!/usr/bin/env python3
"""
Unified decoder for Apple iCloud (X-ICL-*) and Proofpoint/Cloudmark (X-MANTSH) email headers.

Combines:
  - IcloudXorDecrypter : Base64 + cyclic 8-byte XOR key ('uyfwx06b') for X-ICL-Info
  - MantshXorDecrypter : 6-bit prefix skip + Base64 + single-byte XOR (0x2a) for X-MANTSH
  - HeaderPipelineAnalyzer : Single-pass decoding and cross-header consistency verification
"""

from __future__ import annotations

import base64
import datetime
import re
import uuid
from dataclasses import dataclass
from typing import Optional


@dataclass
class IclDecodeResult:
    plaintext: str
    fields: dict[str, str]


@dataclass
class MantshDecodeResult:
    plaintext: str
    fields: dict[str, list[str]]


@dataclass
class PipelineAnalysisResult:
    icl: Optional[IclDecodeResult]
    mantsh: Optional[MantshDecodeResult]
    repid_timestamp_utc: Optional[str]
    cross_checks: dict[str, Optional[bool]]


class IcloudXorDecrypter:
    """Decoder for X-ICL-Info headers (Base64 + cyclic 8-byte XOR key 'uyfwx06b')."""

    XOR_KEY: bytes = b"uyfwx06b"

    @classmethod
    def decrypt(cls, raw_header: str, key: bytes = XOR_KEY) -> str:
        cleaned = re.sub(r"\s+", "", raw_header)
        if cleaned.lower().startswith("x-icl-info:"):
            cleaned = cleaned.split(":", 1)[1]
        padded = cleaned + "=" * (-len(cleaned) % 4)
        raw = base64.b64decode(padded)
        dec = bytes(b ^ key[i % len(key)] for i, b in enumerate(raw))
        return dec.decode("utf-8", errors="replace")

    @classmethod
    def parse(cls, raw_header: str, key: bytes = XOR_KEY) -> IclDecodeResult:
        plaintext = cls.decrypt(raw_header, key=key)
        fields: dict[str, str] = {}
        for k, v in re.findall(r"(\w+)=([^\s]+)", plaintext):
            fields[k] = v
        return IclDecodeResult(plaintext=plaintext, fields=fields)

    @staticmethod
    def decode_uuidv7_timestamp(repid: str) -> datetime.datetime:
        u = uuid.UUID(repid.strip())
        if u.version != 7:
            raise ValueError(f"Expected UUIDv7, got version {u.version}: {repid}")
        ms = int.from_bytes(u.bytes[:6], "big")
        return datetime.datetime.fromtimestamp(ms / 1000.0, tz=datetime.timezone.utc)


class MantshXorDecrypter:
    """Decoder for X-MANTSH headers (1-char/6-bit prefix + Base64 + single-byte XOR 0x2a)."""

    XOR_KEY: int = 0x2A

    @classmethod
    def decrypt(cls, raw_header: str) -> str:
        cleaned = re.sub(r"\s+", "", raw_header)
        if cleaned.lower().startswith("x-mantsh:"):
            cleaned = cleaned.split(":", 1)[1]

        if len(cleaned) < 2:
            raise ValueError("X-MANTSH string is too short.")

        aligned_b64 = cleaned[1:]
        padded_b64 = aligned_b64 + "=" * (-len(aligned_b64) % 4)
        raw_bytes = base64.b64decode(padded_b64)
        decoded_bytes = bytes(b ^ cls.XOR_KEY for b in raw_bytes)
        return decoded_bytes.decode("utf-8", errors="replace")

    @classmethod
    def parse(cls, raw_header: str) -> MantshDecodeResult:
        plaintext = cls.decrypt(raw_header)
        fields: dict[str, list[str]] = {}
        for part in plaintext.split(";"):
            part = part.strip()
            if not part or "=" not in part:
                continue
            key, value = part.split("=", 1)
            fields.setdefault(key.strip(), []).append(value.strip())
        return MantshDecodeResult(plaintext=plaintext, fields=fields)


class HeaderPipelineAnalyzer:
    """Single-pass analyzer for both Apple Inbound (X-ICL-*) and Proofpoint (X-MANTSH) layers."""

    @staticmethod
    def analyze(
        x_icl_info: Optional[str] = None,
        x_icl_repid: Optional[str] = None,
        x_icl_score: Optional[str] = None,
        x_mantsh: Optional[str] = None,
        x_proofpoint_guid: Optional[str] = None,
    ) -> PipelineAnalysisResult:
        icl_res = IcloudXorDecrypter.parse(x_icl_info) if x_icl_info else None
        mantsh_res = MantshXorDecrypter.parse(x_mantsh) if x_mantsh else None

        repid_ts = (
            IcloudXorDecrypter.decode_uuidv7_timestamp(x_icl_repid).isoformat()
            if x_icl_repid
            else None
        )

        mr_matches_score: Optional[bool] = None
        if icl_res and x_icl_score:
            mr_matches_score = icl_res.fields.get("mr") == x_icl_score.strip()

        mantsh_id_matches_guid: Optional[bool] = None
        if mantsh_res and x_proofpoint_guid:
            ids = mantsh_res.fields.get("id", [])
            mantsh_id_matches_guid = x_proofpoint_guid.strip() in ids

        return PipelineAnalysisResult(
            icl=icl_res,
            mantsh=mantsh_res,
            repid_timestamp_utc=repid_ts,
            cross_checks={
                "mr_equals_x_icl_score": mr_matches_score,
                "mantsh_id_equals_proofpoint_guid": mantsh_id_matches_guid,
            },
        )


def _encode_mantsh_for_test(plaintext: str, prefix_char: str = "1") -> str:
    xored = bytes(b ^ MantshXorDecrypter.XOR_KEY for b in plaintext.encode("utf-8"))
    return prefix_char + base64.b64encode(xored).decode("ascii").rstrip("=")


def _run_self_test() -> None:
    samples = [
        (
            "TLVWA Thüringen (28.10.2026)",
            "01a18261-7e79-763a-8a63-293ee31a7e18",
            "2.33303322422",
            "GAtbRVYDBVFFSlVFSgQEUFUKE0oWX1gHVQoPB0UBD1dbSF9GVgECTERJVlcdVAsvFAsfWjleWEw4EBQfHV5YIgEVEAAZHkIKABwUHhZXUwxbHQNXHlQLFhkPERZWRF4XEAsPGR9VWEwRHEYFGw1FFRAXSAAdQlgHBzkPFBRfQwZbGgkaWFhTDhpEDhIKXVMRQUhIAxdCXwwSEEgZHUQWEgELWx8dQlsHBk1XWQxfRAsbHg9ZFlVCQhEdWwMURkEDWw0OAh1CXwwSHAhZHFUWDxwdW0tMUwQERkwFQU4BVwBBTQROGQkDBEBBUxRJAgVTREEEFDhEWhQCGEgDEEVTEBwXARIWHlIHSw==",
        ),
        (
            "Deutsche Bank (05.11.2026)",
            "01a1aab9-0e33-78db-90b9-1e1c8e30fd24",
            "2.33303322422",
            "GAtbRVYDBVFFSlVFSgQEUFUKE0oWX1gHVQoPB0UBAFJbQVVZSgIYU0JZAxNFVFRMGxZLBR1AWhs1HQRZG19bQhMdWxMaHlUNGFkUFEVDQQcbVxESCl5TEDUQBRsXRVJMFhYLVxBVWg1ICgsDCAICTBEbSBQXXRYSAQtbBBVERlBBVwIVVlNZD1UdAkocUhgBGhRGGhFUC15FSVY2LlF4JzI/MiUtdX5QNR0EWRtfW1w=",
        ),
        (
            "Burda Compliance (17.11.2026)",
            "01a1ea0b-c508-7e54-aaac-7fd1b03dd941",
            "2.333033023320",
            "GAtbRVYDBVFFSlVHSgMFUEVZFQJFXlkMEFkVHggNA1BbSFZGVgEAW1tIVEJYVVJfNhYLBxRZVwwWHCYVDUJSA1saCRpYVlJfFwwUExkeVQ0YWRQURUNBBxtXERIKXlMQNRAFGxdFUkwWFgtXEFVaDUg7IyIoAg5TNixWR0oeWRcBGwkCFlQYEgcWEhIbRF8NG1cJAgxcWQ0eVwUYFRBGFgdECxYRXBsFEAsLFhZJWA0HDQ4WAl9YU0RJVEdJAgNMGgwSFRdFWAZbCRQYDFVVFhwWCFkXRUIOGhYNWRtfW0IRHVsVDUJSA1saCRpYXV8GSEUgJS5gBFpENCRCQQAPWzdNJUBBAHJaMUBRRzpzA1UxTyI0QAd0UDU/NCEoAg5TODtTTkgJGCYwLDZFQAEYMic2Ilk3ZWIuOjYtWTt/e1w=",
        ),
        (
            "Google Listserv (24.11.2026)",
            "01a20c75-07a1-7f22-b8f8-58d8691294a7",
            "2.333033234230",
            "GAtbRVYDBVFFSlVFSwQEUUVZFQJFXlkMEFkVHggNBFJMV15CVgIEUFtIX0BYVVJfRggiAD5RTjs+OCwiPwN+JzE6LkBIcQVPD05NNDx3BSc0N1MzPAV3UVtIIjU4XF8RAQoDBQ4eVA0AFwUSCx5RDRoeChJWU1kPVR8CSh9fWQUZHEgUF10WEBZEFQAdXhgVEAsIEgpwXwEZFhMTVlNZD1URAxsXDVsDHBVLBhMBGwREQFFZH19ZBRkcSBQXXRYSAQtbGhlZWk8EEldaHgEPVVseCRgfXFNMFhYLVxxUCwUaFgEbHR5VDRhZCx4cDQpSRUlWR0gABlJFSVYTSAVXUBNJUEFJAAYDTRpRNx9fWQUZHEgUF10I",
        ),
        (
            "Funke Medien (24.11.2026)",
            "01a20e43-3d03-78a2-bfc6-124e7400cbf6",
            "2.323033224220",
            "GAtbRVYDBFFFSlVFSgQEUEVZFQJFXlkMEFkVHggNDlpbTl9ZSgABTEJORhIcDVgNBxwWGwFwUBcbEgMaHVRfBxtXAhJYVlJfEwwIHB1dUwYcHAhZHFUWEBZEFQAdXhgVEAsIEgpwXwEZFhMTVlNZD1URAxsXDVsWFEhIEQ1eXQcYHAIeHV4YBhBZFgMKDVsWFEhIEQ1eXQcYHAIeHV4YBhBZAhNFRVgJGxYRGVhdXwZIRVdDQAYGUkFOVU5WBA9bQ09IRk8JA1dGTFBGTAcCUzUcFSUdQFobOhcDJzkABBRbHxMZE1VbBxEQAxlWVFNc",
        ),
    ]

    print("=== 1. X-ICL-* LAYER VERIFICATION ===")
    for label, repid, score, info_b64 in samples:
        res = HeaderPipelineAnalyzer.analyze(
            x_icl_info=info_b64,
            x_icl_repid=repid,
            x_icl_score=score,
        )
        assert res.cross_checks["mr_equals_x_icl_score"] is True
        assert res.icl is not None
        print(
            f"[OK] {label:28s} | ts={res.repid_timestamp_utc} | "
            f"dd={res.icl.fields.get('dd'):20s} | mr==Score"
        )

    print("\n=== 2. X-MANTSH + CROSS-LAYER VERIFICATION ===")
    mantsh_plain = (
        "fs=1005; sn=Cvj0BjfbNpz; sg=Deliver; us=206; ug=None; "
        "sc=0[0:0],186[143:0],20,0; st=FFS; id=rxzzlajZf8dqzYltwG--UCzA6OyBibi2; "
        "ip=209.85.128.46; ZB=ECK1sJovz2t:30; ZB=DsCbbkt7IQ4:48; ZU=HHUtd61whjI:-48;"
    )
    mantsh_header = "X-MANTSH: " + _encode_mantsh_for_test(mantsh_plain)
    res2 = HeaderPipelineAnalyzer.analyze(
        x_mantsh=mantsh_header,
        x_proofpoint_guid="rxzzlajZf8dqzYltwG--UCzA6OyBibi2",
    )
    assert res2.mantsh is not None
    assert res2.cross_checks["mantsh_id_equals_proofpoint_guid"] is True
    assert len(res2.mantsh.fields["ZB"]) == 2
    print(f"[OK] X-MANTSH decoded | sg={res2.mantsh.fields['sg']} | ZB={res2.mantsh.fields['ZB']}")
    print("[OK] Cross-check X-MANTSH.id == X-Proofpoint-GUID passed.")


if __name__ == "__main__":
    _run_self_test()
