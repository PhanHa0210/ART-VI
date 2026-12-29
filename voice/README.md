# Local Vietnamese narration (CPU)
This optional module uses VieNeu SDK 3.9.0, INT8 ONNX and stock presets, with locally verified files. No personal voice, text, recordings, model weights, or output media are included. This is a standalone script, not hosted inference. Internet is needed only for dependency installation and the explicit model provisioning command. Synthesis must run offline.

## Setup
Use Python 3.12 or an SDK-supported Python release and install into an isolated environment. Pin versions in `requirements.txt`; availability of platform-specific wheels is not guaranteed. If installation fails, inspect dependency compatibility rather than silently substituting models.

Windows (PowerShell):
```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe models.py download --asset-root assets
.venv\Scripts\python.exe speak.py --asset-root assets --check
.venv\Scripts\python.exe speak.py --asset-root assets --voice "Thiện Minh" --text-file narration.txt --out output --offline-confirmed
```
Linux/macOS:
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python models.py download --asset-root assets
.venv/bin/python speak.py --asset-root assets --check
.venv/bin/python speak.py --asset-root assets --voice "Thiện Minh" --text-file narration.txt --out output
```
`narration.txt` is a user-created UTF-8 text file (one paragraph per line). Choose an exact SDK stock preset with `--voice`. Use `--plan path/to/script.json` instead for structured paragraphs and variable pause_ms. Disconnect network or block process egress before Windows synthesis and add `--offline-confirmed`. Linux enforces the socket guard for synthesis. WAVs and a paragraph-level cue manifest are generated into a new directory; do not reuse an existing output directory. Never infer word-level caption timing from paragraph cues. Listen to the actual rendered output before publishing, particularly numbers and medical terms.

## Model provenance
- [VieNeu-TTS v3 Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo), intended pinned revision `b5daee790bf7f94da74232259b4d8388dd2b80a7`.
- [MOSS Audio Tokenizer Nano ONNX](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX), intended pinned revision `ceff0d0749bfb3fa2d61149794ec6feef0d1e1ae`.
- `model-manifest.json` records filenames, sizes and SHA-256 fingerprints of assets successfully used locally. The pinned upstream revisions are intended sources; their byte-for-byte equivalence was not independently verified. The downloader fails closed on any mismatch, and will not overwrite incompatible files. Inspect the upstream licensing/model cards before use, redistribution or commercial deployment. Model weights and third-party packages are separately licensed and not included here.
- Stock assets total 210,376,962 bytes. Optional `models.py download --extended --asset-root assets` provisions four additional encoder/denoiser files (326,664,710 bytes total) for compatible local SDK workflows; optional reference mode is described below. Never use someone's private recording without authorization. Keep reference voices/embeddings out of version control.
- Public scaffolding is derived from a prior successfully exercised local stock workflow but the revised packaging and Windows/macOS setup have not been end-to-end tested. No model files are downloaded by tests. Always test the actual target computer before delivery.

## Optional consented reference mode (experimental)
Only use your own voice or a voice whose owner explicitly authorized this synthesis. Do not include recordings or generated reference profiles in a shared repository. Provision the additional four files before working offline:
```bash
python models.py download --asset-root assets --extended
python speak.py --asset-root assets --text-file narration.txt --out output --reference my-local-reference.wav --i-have-consent
```
The reference must be a local 3–8 second mono 16-bit PCM WAV. Linux synthesis installs a verified seccomp socket guard before loading the file or SDK (requires libseccomp). If this fails, synthesis stops. Other operating systems require physically disconnecting the network or reliably blocking process egress in the OS firewall **before** adding `--offline-confirmed`; the program cannot verify that condition on non-Linux systems. Environment switches disable SDK remote downloads, telemetry, and use only local CPU assets. The program uses SDK `encode_reference(..., denoise=True)` and passes the embedding/codes directly to `infer` in memory, with watermark requested, does not intentionally save any reference or embedding, and never silently substitutes a stock voice. The synthesized WAV is still personal data; keep output private when appropriate. Application-level guards do not eliminate all OS-level risks (such as swap, backups, or crash dumps). This optional wrapper follows the previously exercised SDK 3.9.0 call path and was checked without a live reference; actual voice quality and SDK reference enrollment require a target-system test.
