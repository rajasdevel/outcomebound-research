---
last_checked: 2026-10-04
volatility: VOLATILE (the free tier, prices and model lineup change often)
sources:
  - https://docs.fish.audio/developer-guide/models-pricing/deprecations.md (read 2027-01-01)
  - https://docs.fish.audio/developer-guide/models-pricing/migrate-from-transcribe-1.md (read 2027-01-01)
  - https://docs.fish.audio/developer-guide/models-pricing/models-overview
  - https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits
  - https://docs.fish.audio/developer-guide/core-features/emotions
  - https://docs.fish.audio/api-reference/openapi.json
  - https://fish.audio/blog/s2-1-pro-free-api/
  - https://huggingface.co/fishaudio/s2-pro
  - https://artificialanalysis.ai/text-to-speech
  - https://huggingface.co/fishaudio/drama-3 (read 2026-10-31)
  - https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE (read 2026-10-31)
  - https://huggingface.co/api/models/fishaudio/drama-3/commits/main (read 2026-10-31)
  - https://docs.fish.audio/features/text-to-speech/drama-3 (read 2026-10-31)
  - https://docs.fish.audio/api-reference/openapi.json (read 2026-10-31)
  - https://docs.fish.audio/developer-guide/models-pricing/models-overview (read 2026-12-22)
  - https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits (read 2026-12-22)
  - https://docs.fish.audio/developer-guide/models-pricing/deprecations (read 2026-12-22)
  - https://docs.fish.audio/developer-guide/getting-started/changelog (read 2026-12-22)
  - https://docs.fish.audio/api-reference/openapi.json (read 2026-12-22)
  - https://docs.fish.audio/developer-guide/models-pricing/models/s3-pro (read 2026-12-22)
  - https://docs.fish.audio/features/duplex-api (read 2026-12-22)
  - https://docs.fish.audio/features/fish-realtime (read 2026-12-22)
  - https://huggingface.co/fishaudio/realtime1-mini-thinker (read 2026-12-22)
  - https://artificialanalysis.ai/text-to-speech (read 2026-12-22)
---

# Fish Audio

Fish Audio sells a text-to-speech API, speech-to-text APIs, a full-duplex speech API, a speech-to-speech voice agent API, voice cloning, voice design and a voice-agent platform. [as-of 2026-12-22] It recommends `transcribe-2-pro` for recordings and `transcribe-stream-2` for live audio; `transcribe-1-pro` and `transcribe-stream-1` are legacy, and the planned last day of `transcribe-1` was 2026-12-31 [fish-models-1222] [fish-deprecations]. [as-of 2027-01-01] Fish Audio's plan gives its later requests to `transcribe-2-pro`, also those that send no `model` header. That model's text can contain speaker markers and cues such as `[laughter]`, which code that reads the transcript may not expect (inference). The change itself is UNVERIFIED: the page still called it a future one, and no request was sent [refresh-jan1-17]. This folder holds its speech synthesis, full-duplex and speech-to-speech models [as-of 2026-12-22]. A user directs the text-to-speech models with natural-language cues in square brackets. The facts were read on 2026-10-04, except passages that carry a later date [as-of 2026-12-22].

## Models and lineage

[as-of 2026-12-22] Fish Audio draws S3 Pro, Drama 3 and Live 3 as three branches from S2.1 Pro, and recommends S3 Pro for text to speech [fish-models-1222].

| Class | Model (API id) | Released | Status and notes |
| --- | --- | --- | --- |
| Fish Audio S Pro | [S3 Pro](s3-pro.md) (`s3-pro`) | 2026-12-02 | GA, hosted; recommended and default text-to-speech model; 68 languages [fish-s3] [fish-changelog] [as-of 2026-12-22] |
| Fish Audio Drama | [Drama 3](drama-3.md) (`drama-3`) | 2026-10-13 | GA, hosted and open weights; directed performances and multiple speakers [fish-drama3-docs] [fish-changelog] [as-of 2026-12-22] |
| Fish Audio Live | [Live 3](live-3.md) (`live-3`) | 2026-11-10 (Agent Platform); Duplex API 2026-12-07 | GA, hosted; full duplex; the Duplex API needs your own language model, and the Agent Platform offers one of Fish Audio's too [fish-duplex] [fish-changelog] [as-of 2026-12-22] |
| Fish Audio Realtime Mini | [Realtime1-Mini](realtime-1-mini.md) (`realtime-1-mini`) | 2026-12-14 | GA, hosted; speech-to-speech voice agent; open weights for the reasoning model and the turn detector only [fish-realtime] [fish-hf-thinker] [fish-changelog] [as-of 2026-12-22] |
| Fish Audio S Pro | [S2.1 Pro](s2.1-pro.md) (`s2.1-pro`) | 2026-06-23 | listed as legacy, still served; 83 languages [fish-models-1222] [fish-blog-s21] [as-of 2026-12-22] |
| Fish Audio S Pro | [S2 Pro](https://github.com/rajasdevel/outcomebound-research/blob/fbfabe28269ab27de294ebebc4ce5ba6fcf588e8/models/fishaudio/s2-pro.md) (`s2-pro`) | 2026-03-09 | listed as legacy, still served; open weights under a research licence. Its file was removed from this library (two generations of each class); the link is the last revision [fish-models-1222] [fish-hf-s2] [as-of 2026-12-22] |

- `s3-pro-free` is the free tier of S3 Pro, without TTFA, DPA or zero-data-retention guarantees. It replaces `s2.1-pro-free`. Requests for `s2.1-pro-free` are still served by the legacy S2.1 free model and are not rerouted [fish-s3] [fish-deprecations]. [as-of 2026-12-22]
- S1 (`s1`) uses parenthesis cues, a fixed list of 64+ expressions and no multi-speaker mode [fish-models]. Its planned last day was 2026-12-31; by the plan, later `s1` requests are served and billed as `s3-pro` (UNVERIFIED, not tested) [as-of 2027-01-01] [fish-deprecations] [fish-changelog] [refresh-jan1-17]. [as-of 2026-12-22] It has no file here.
- **Drama 3 [as-of 2026-10-31].** `drama-3` has its [own file](drama-3.md) [as-of 2026-12-22]. It takes plain-language directions in square brackets, paired word tags such as `<whisper>` and `<emphasis>`, phoneme tags and speaker tags. It costs US$50 per million UTF-8 bytes [fish-drama3-docs]. The US$10 launch price ended on 2026-12-14 (2026-12-15 08:00 UTC) [as-of 2026-12-22] [fish-pricing-1222]. Its weights are on Hugging Face as `fishaudio/drama-3`: a mixture of experts with 35B parameters and 3B active per token, and speaker tags for up to 16 characters in one text. Hugging Face shows the repository created on 2026-10-01; its commit history starts on 2026-10-13, and the weights were uploaded again on 2026-10-29. The card metadata names the `fish-audio-research-license`, but the LICENSE file is the Fish Audio Community License 1.0 (2026-10-13). That licence allows research and non-commercial use, allows commercial use while the revenue of the licensee and its affiliates over the prior 12 months is below US$500,000, and requires a separate licence, at any revenue, to let third parties generate speech or other audio from input that they supply (API, model hosting, or a product mainly for voice generation); the [Drama 3 file](drama-3.md) gives the client-deployment condition and the exclusions [hf-drama3] [hf-drama3-commits] [hf-drama3-license].

## API surface

- **Text to speech [as-of 2026-12-22].** `POST /v1/tts` (and the with-timestamps routes and the `/v1/tts/live` WebSocket) with a Bearer key and the model in a `model` header, not in the body. On a WebSocket from a browser or client app, use `?model=<id>` or the `"model", "<id>"` subprotocol pair. A request that selects no model, or an unknown one, is served and billed as `s3-pro`; before 2026-12-08 it was `s2.1-pro`. Select `s2.1-pro` to keep S2.1 Pro [fish-openapi-1222] [fish-changelog]. The overview lists only `POST /v1/tts` for Drama 3; the WebSocket schema also accepts it [fish-models-1222] [fish-openapi-1222].
- **Live 3 [as-of 2026-12-22].** The Duplex API, `wss://api.fish.audio/v1/duplex/converse`, in 8 languages; also the Agent Platform (`voice.engine: "live3"`) [fish-models-1222] [fish-duplex].
- **Realtime1-Mini [as-of 2026-12-22].** `wss://api.fish.audio/v1/realtime?model=realtime-1-mini` (OpenAI Realtime protocol, GA event names) or `POST /v1/chat/completions` [fish-realtime].
- **Text-to-speech WebSocket events.** The text-to-speech WebSocket takes `start`, `text`, `flush` and `stop` events [fish-openapi].
- **Voices.** Saved voice models, inline references, a voice library, and voice design candidates (`voice-design-1`) [fish-openapi] [fish-voice-design].
- **Price basis [as-of 2026-12-22].** Text to speech is per million UTF-8 bytes of input text: US$15 for `s3-pro`, `s2.1-pro`, `s2-pro` and `s1`, US$50 for `drama-3`, US$0 for `s3-pro-free`. With a pronunciation dictionary that has alias rules, the bill counts the text after replacement. `live-3` on the Duplex API is US$1.00 per session hour. The Realtime WebSocket is US$1.20 per session hour; Chat Completions is billed per token [fish-pricing-1222].
- **Concurrency [as-of 2026-12-22].** API concurrent requests follow the plan: 5 pay as you go, 10 Starter, 15 Growth, 50 Scale, custom for Enterprise. Agent Platform calls have their own limits. Topping up credit does not raise it [fish-pricing-1222].

## Prompting guides

Fish Audio publishes an emotion control page (tags, placement rules, layering, dos and don'ts), a fine-grained control page (phonemes, pause words, effects), a models overview and a voice design guide [fish-emotions] [fish-fine]. [as-of 2026-12-22] It also has a page for [S3 Pro](https://docs.fish.audio/developer-guide/models-pricing/models/s3-pro), a [Drama 3](https://docs.fish.audio/features/text-to-speech/drama-3) guide, a [Duplex API](https://docs.fish.audio/features/duplex-api) guide and a [Fish Realtime](https://docs.fish.audio/features/fish-realtime) guide [fish-s3] [fish-drama3-docs] [fish-duplex] [fish-realtime].

## System-card practice

Fish Audio publishes a model card and an arXiv report for the open S2 Pro model [fish-hf-s2]. [as-of 2026-12-22] Drama 3 has a Hugging Face card and an arXiv report. The open parts of Realtime1-Mini have Hugging Face cards, and its turn detector has an arXiv report. It publishes no system card for the hosted S2.1 Pro in the pages read [fish-hf-s2]. No system card was found for any of the four newer models, and the pages read give no safety evaluation of them; see the model files [hf-drama3] [fish-hf-thinker].

## Family-wide behaviour

- Square brackets for the S2 models, S3 Pro [as-of 2026-12-22] and Drama 3; parentheses for S1 [fish-models] [fish-s3].
- [as-of 2026-12-22] S3 Pro accepts `temperature`, `top_p` and `repetition_penalty` but they have no effect, and the service manages chunking. Do not carry S2.1 Pro settings across without a check [fish-s3] [fish-changelog].
- [as-of 2026-12-22] Artificial Analysis quality Elo on its text-to-speech page: S3 Pro 1339.91, Drama 3 1279.35, S2.1 Pro (an Oct 2026 entry) 1177.52, S2 Pro 1100.79. On 2026-10-04 it showed S2.1 Pro at 1141.15 and S2 Pro at 1117.15 [aa-tts-board-1222] [aa-tts-board].

## Open questions

- The text limit per request. Which licence governs the Drama 3 weights when the card metadata differs from the LICENSE file and the card text [as-of 2026-12-22].

## Sources

- [fish-models] https://docs.fish.audio/developer-guide/models-pricing/models-overview (kind L, read 2026-10-04)
- [fish-emotions] https://docs.fish.audio/developer-guide/core-features/emotions (kind L, read 2026-10-04)
- [fish-fine] https://docs.fish.audio/developer-guide/core-features/fine-grained-control (kind L, read 2026-10-04)
- [fish-openapi] https://docs.fish.audio/api-reference/openapi.json (kind L, read 2026-10-04)
- [fish-pricing] https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits (kind L, read 2026-10-04)
- [fish-voice-design] https://docs.fish.audio/features/voice-design (kind L, read 2026-10-04)
- [fish-blog-s21] https://fish.audio/blog/s2-1-pro-free-api/ (kind L, read 2026-10-04)
- [fish-drama3-docs] https://docs.fish.audio/features/text-to-speech/drama-3 (kind L, read 2026-10-31)
- [fish-openapi-1031] https://docs.fish.audio/api-reference/openapi.json (kind L, read 2026-10-31)
- [hf-drama3] https://huggingface.co/fishaudio/drama-3 (kind L, read 2026-10-31)
- [hf-drama3-commits] https://huggingface.co/api/models/fishaudio/drama-3/commits/main (kind L, read 2026-10-31)
- [hf-drama3-license] https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE (kind L, read 2026-10-31)
- [fish-hf-s2] https://huggingface.co/fishaudio/s2-pro (kind L, read 2026-10-04)
- [aa-tts-board] https://artificialanalysis.ai/text-to-speech (kind M, read 2026-10-04)
- [fish-models-1222] https://docs.fish.audio/developer-guide/models-pricing/models-overview (kind L, read 2026-12-22)
- [fish-pricing-1222] https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits (kind L, read 2026-12-22)
- [fish-deprecations] https://docs.fish.audio/developer-guide/models-pricing/deprecations (kind L, read 2026-12-22)
- [fish-changelog] https://docs.fish.audio/developer-guide/getting-started/changelog (kind L, read 2026-12-22)
- [fish-openapi-1222] https://docs.fish.audio/api-reference/openapi.json (kind L, read 2026-12-22)
- [fish-s3] https://docs.fish.audio/developer-guide/models-pricing/models/s3-pro (kind L, read 2026-12-22)
- [fish-duplex] https://docs.fish.audio/features/duplex-api (kind L, read 2026-12-22)
- [fish-realtime] https://docs.fish.audio/features/fish-realtime (kind L, read 2026-12-22)
- [fish-hf-thinker] https://huggingface.co/fishaudio/realtime1-mini-thinker (kind L, read 2026-12-22)
- [aa-tts-board-1222] https://artificialanalysis.ai/text-to-speech (kind M, read 2026-12-22)
