# Real Jarvis voice model

This folder contains a local English (US) Jarvis voice model and its Piper-style inference configuration.

| File | Purpose |
| --- | --- |
| `en_US-Jarvis_Real-medium.onnx` | ONNX voice model (approximately 64 MB) |
| `en_US-Jarvis_Real-medium.onnx.json` | Companion phoneme, audio, and inference configuration |

The configuration identifies `en_US-Jarvis_Real-medium`, uses the `en-us` eSpeak voice, and specifies a 22,050 Hz sample rate. Keep both filenames together when copying or deploying the model.

## Use with Piper

With a compatible Piper CLI installed, run from this folder:

```sh
echo "Welcome home." | piper --model en_US-Jarvis_Real-medium.onnx --config en_US-Jarvis_Real-medium.onnx.json --output_file welcome.wav
```

CLI options depend on the Piper distribution you install. For Home Assistant, use a Piper/Wyoming service that supports custom models, copy both files into its model directory, and select the model using that service's configuration. This repository does not include a running voice service or an add-on configuration.

## Validation and provenance

Confirm the service can load both files and synthesize a short phrase before selecting it for an Assist pipeline. No training code, model card, or license was present in the imported local folder; establish the model's provenance and usage terms before redistributing or using it beyond your intended personal setup.
