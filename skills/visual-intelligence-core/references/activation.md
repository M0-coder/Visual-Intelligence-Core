# Activation smoke test — 0.3.1 experimental

Read the actual local SKILL.md and report its version and observed origin: native host, attached archive, local directory, remote reference or unknown. Do not use a remote lookup as evidence of local activation. Native installation remains NOT_VERIFIED unless the host exposes separate authoritative evidence.

When a local ZIP and independently supplied expected SHA-256 are available, run `python scripts/runtime.py verify ARCHIVE EXPECTED_SHA256` from the skill directory. The verifier checks exact archive identity, members, sizes and version; it does not establish host-native installation or signer authenticity. Never derive the expected digest from the same untrusted archive. If either input is unavailable, report NOT_VERIFIED. Do not extract untrusted archives.

Run `python scripts/runtime.py discover` for local tool discovery. Executable paths and import specifications are discovery only. For actual operations, preserve raw output, command/configuration, tool version, candidate digest and target context. Mark observations by control ID and separate infrastructure failure from artifact failure. A PASS in a different context is not portable proof.

Use the routing helper only with explicitly supplied capability observations; these remain caller-reported until corroborated. Never claim a route executed from a routing recommendation. Never replace editable 3D with a flat picture without scope authorization.

Fixtures:
- Night city and cursor parallax: deliver an independent executable prototype when implementation is requested; compare fallback and motion reduction with actual tests.
- Blurred photo: preserve source, compare against baseline, distinguish estimated detail from recovered fact.
- Editable building: deliver editable geometry and inspect scale and multiple views.
- Missing capability: do not fabricate execution; offer a compatible method or report blocked.

Return an evidence bundle or explicit NOT_VERIFIED for each missing control. Counts must match unique controls. Conversational compliance is not native installation, runtime certification or rendering performance.
