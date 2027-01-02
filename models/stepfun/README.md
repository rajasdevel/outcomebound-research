---
last_checked: 2026-10-03
volatility: MONITOR (lineage, guides and API behaviour change at each release)
sources:
  - https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release (read 2027-01-02)
  - https://platform.stepfun.ai/docs/en/guides/model-migration (read 2027-01-02)
  - https://platform.stepfun.ai/docs/en/guides/models/audio
  - https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime
  - https://platform.stepfun.ai/docs/en/guides/models/stepaudio-2.5-realtime
  - https://platform.stepfun.ai/docs/en/api-reference/realtime/chat (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/pricing/details (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/model-migration (read 2026-12-22)
  - https://arxiv.org/abs/2609.14005
  - https://arxiv.org/abs/2605.23463
  - https://runtimewire.com/article/stepfun-stepaudio-3-five-audio-models
  - https://artificialanalysis.ai/speech-to-speech
  - https://huggingface.co/stepfun-ai/Step-Audio-EditX
  - https://arxiv.org/abs/2511.03601
  - https://artificialanalysis.ai/text-to-speech/models/step-audio-editx-mar-2026
  - https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release (read 2026-12-22)
  - https://www.stepfun.com/step-5 (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/models/audio (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/models/step-5 (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-tts (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/models/stepaudio-2.5-tts (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/models/overview (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/api-reference/chat/chat-completion-create (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/api-reference/chat/messages-create (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/api-reference/responses/responses-create (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/step-plan/integrations/reasoning-api (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/announcements/step-5-preview-retirement (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/api-reference/audio/create-audio (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/api-reference/audio/ws-audio (read 2026-12-22)
  - https://platform.stepfun.ai/docs/en/guides/developer/prompt (read 2026-12-22)
  - https://artificialanalysis.ai/models/step-5 (read 2026-12-22)
  - https://artificialanalysis.ai/text-to-speech (read 2026-12-22)
---

# StepFun

StepFun is a Shanghai AI lab. [as-of 2026-12-22] It sells text, multimodal and audio models through its Open Platform. Its image generation APIs stopped on 2026-10-10 [step-lifecycle]. This folder holds its flagship model [Step 5](step-5.md), its realtime speech-to-speech models, its speech synthesis model [StepAudio 3 TTS](stepaudio-3-tts.md) and its open-weight speech editing model Step-Audio-EditX. StepFun's other text models are outside this library. Everything here was read on 2026-10-03, except the Step-Audio-EditX text, which was read on 2026-10-04, and passages tagged with a later date.

## Models and lineage

| Class | Generation | Model | Notes |
| --- | --- | --- | --- |
| Step | 5 | [Step 5](step-5.md) | [as-of 2026-12-22] `step-5`, the flagship model for agentic work; text, image and video in, text out; 1M-token window. The card records it as `ga`. StepFun gives no release date; Artificial Analysis gives 2026-11-30 [step-5-page] [aa-step5] |
| StepAudio Realtime | 3 | [StepAudio 3 Realtime](stepaudio-3-realtime.md) | [as-of 2026-12-22] `stepaudio-3-realtime`, generally available since 2026-12-18 (UTC+8). Full-duplex, think-while-speaking, voice agent layer [step-release] |
| StepAudio Realtime | 3 | [StepAudio 3 Realtime (preview)](stepaudio-3-realtime-preview.md) | [as-of 2027-01-02] `stepaudio-3-realtime-preview`. Its planned last day was 2026-12-31 (UTC+8), and whether it still works is UNVERIFIED [step-release-jan2] |
| StepAudio Realtime | 2.5 | [StepAudio 2.5 Realtime](stepaudio-2.5-realtime.md) | End-to-end speech-to-speech over WebSocket; billed by token [step-25-realtime] [step-pricing]. [as-of 2027-01-02] Its planned last day was 2026-12-24, and whether it still works is UNVERIFIED [step-lifecycle-jan2] |
| StepAudio TTS | 3 | [StepAudio 3 TTS](stepaudio-3-tts.md) | [as-of 2026-12-22] `stepaudio-3-tts`, speech synthesis with natural-language and inline direction, a voice actor model. Release date 2026-09-15 by a trade report, 2026-11-19 by Artificial Analysis. StepFun's pricing page calls the family generally available, and the GA list of the release notice does not name TTS [step-release] [step-pricing] [runtimewire-step] [aa-tts] |
| Step-Audio EditX | none numbered | [Step-Audio-EditX](step-audio-editx.md) | Open weights (3B). Edits the emotion, speaking style and paralinguistic sounds of a speech clip, and clones a voice; closed lists of 14 emotions, 32 styles and 22 sound tags; released 2025-11-12, updated 2026-01-23; a voice actor model [hf-editx] |

StepFun released five StepAudio 3 models on about 2026-09-15: realtime, ASR, TTS, a unified audio generation model and a music model. The StepAudio 2.5 family came earlier in 2026 with TTS, ASR, chat and realtime models, and its technical report is dated 2026-05-22. A trade report gives the StepAudio 3 date [runtimewire-step] [step-audio-models] [step-paper-25]. [as-of 2026-12-22] The preview stage of four StepAudio 3 services (Realtime, Chat, Gen and Music) ended with general availability on 2026-12-18 (UTC+8) [step-release].

Models without a file, with the reason:

- **StepAudio 3 and 2.5 ASR, the 3 Gen and Music models, and the Chat models.** They transcribe speech, generate audio, or take speech and return text. They are not speech-to-speech conversation models, so they have no file [step-audio-models].
- **StepAudio 2.5 TTS.** [as-of 2026-12-22] It is the previous generation of the StepAudio TTS class and is still sold. It takes natural-language and inline direction, so it fits the voice actor scope. No file has been written for it [step-tts-25] [step-pricing]. Artificial Analysis lists it at Elo 1179.06 on its page headline (1181.4 in the page data), and BreezeBlue's own direction benchmark lists it with a score of 3.48 of 5 [aa-step25tts] [bb-blog2].
- **Step 5 Preview, Step 3.7 Flash, Step 3.5 Flash and the other text models.** [as-of 2026-12-22] The [model overview](https://platform.stepfun.ai/docs/en/guides/models/overview) (read 2026-12-22) lists them. No file has been written for them; of the text models, this folder covers the current flagship. `step-5-preview` was retired from Step Plan on 2026-12-18; pay-as-you-go calls to it were not affected [step-5-preview-retirement].
- **`step-audio-2`, `step-1o-audio` and `step-audio-r1.5`.** The pricing page billed them by token under speech models on 2026-10-03; [as-of 2026-12-22] the [pricing page](https://platform.stepfun.ai/docs/en/guides/pricing/details) (read 2026-12-22) no longer lists them. No realtime guide for them was found, and they are older than the two generations in scope [step-pricing].
- **Step-Audio R1.1 (Realtime).** Artificial Analysis lists it with 97.6% on speech reasoning and 1.53 seconds to first audio, and with prices per hour of audio. No StepFun page for it was found on the documentation index (read 2026-10-03), so its status as a model that a person can select is not confirmed [aa-s2s].

## API surface

- **Text models [as-of 2026-12-22].** Chat Completions (`POST /v1/chat/completions`), Messages (`POST /v1/messages`) and Responses (`POST /v1/responses`) on `https://api.stepfun.ai`. Step Plan uses `/step_plan/v1/...` paths. Step 5 takes effort `low` to `max`, in a different field on each API, and costs US$1.00 input, US$0.10 cached input and US$2.70 output per million tokens pay-as-you-go. The [Step 5 file](step-5.md) has the details [step-chat-api] [step-messages-api] [step-responses-api] [step-plan-reasoning] [step-pricing].
- **Speech synthesis [as-of 2026-12-22].** `stepaudio-3-tts` takes `POST /v1/audio/speech` and the WebSocket `/v1/realtime/audio`, at US$14.00 per million billable characters [step-speech-api] [step-ws-api] [step-pricing].
- **Realtime endpoint.** `wss://api.stepfun.ai/v1/realtime?model=<id>`, with `Authorization: Bearer <key>`. [as-of 2027-01-02] Use the id `stepaudio-3-realtime` [step-realtime-api]. The planned last days of `stepaudio-2.5-realtime` (2026-12-24) and `stepaudio-3-realtime-preview` (2026-12-31, UTC+8) have passed [step-lifecycle-jan2] [step-release-jan2].
- **Events.** The event names follow the OpenAI Realtime pattern: `session.update`, `input_audio_buffer.append`, `.commit` and `.clear`, `conversation.item.create` and `.delete`, `response.create` and `response.cancel`, and server events such as `response.audio.delta`. StepFun adds `response.thinking.delta` and `.done`. `modalities` is fixed to text and audio [step-realtime-api].
- **Realtime audio.** `pcm16` in both directions. The 2.5 page states 24 kHz mono [step-realtime-api] [step-25-realtime].
- **Open reference client.** StepFun links an open-source console, `Step-Realtime-Console`, on GitHub [step-realtime-api] [step-model-page-3].
- **Pricing.** [as-of 2026-12-22] `stepaudio-3-realtime` is billed by session time, US$0.125 a minute, counting user and model speech. Session time is rounded up to the next whole second, with a one-second minimum. The 2.5 model is billed by token: US$1.50 input, US$0.30 cached input and US$10.00 output per million tokens [step-pricing].
- **Rate limits.** The Open Platform API has tiers V0 to V4 set by cumulative cash top-up, with concurrency from 5 to 130. [as-of 2026-12-22] These are the pay-as-you-go limits of individual accounts. The pricing page does not say whether the tiers apply to the Realtime API [step-pricing].
- **Open weights.** Step-Audio-EditX runs from the stepfun-ai/Step-Audio-EditX repository (command-line scripts, Gradio app, Docker, vLLM) with weights on Hugging Face and ModelScope; a 4-bit AWQ build exists. About 12 GB of GPU memory is the critical value. StepFun Audio Studio, which needs an Open Platform API key, serves it as a hosted tool [hf-editx].

## Prompting guides

[as-of 2026-12-22] StepFun publishes a [general prompt guide](https://platform.stepfun.ai/docs/en/guides/developer/prompt) for text models, with no guide written for Step 5 ([Step 5 file](step-5.md#how-to-instruct-it)). Direction for StepAudio 3 TTS goes in the `instruction` field and in parentheses in the text ([TTS file](stepaudio-3-tts.md#how-to-instruct-it)) [step-prompt-guide] [step-speech-api].

StepFun publishes no prompting guide for its realtime models. The API reference describes `instructions` as the system message and says it can guide the content and format of replies and audio behaviour, for example speaking quickly or putting emotion in the voice, with no guarantee. The model pages describe use cases and capabilities [step-realtime-api] [step-model-page-3] [step-25-realtime]. For Step-Audio-EditX, the model card lists the edit types (clone, emotion, style, paralinguistic, denoise, vad, speed) and the closed value lists, and says the whisper style needs more than one edit iteration [hf-editx].

## System-card practice

StepFun publishes technical reports on arXiv for the 2.5 family (2026-05-22) and for StepAudio 3 Realtime (2026-09-12, revised 2026-09-19). It publishes no model card or system card with safety results for these models. [as-of 2026-12-22] None was found for Step 5 or StepAudio 3 TTS either [step-5-blog] [step-tts-page]. The API reference warns that Artificial Analysis leaderboard figures come from internal parameter configurations, that actual API behaviour may differ, and that the settings will be opened up in later API versions [step-paper-3] [step-paper-25] [step-realtime-api].

## Family-wide behaviour

- Real-time conversation supports Chinese and English only. StepFun labels other languages as preview for its speech synthesis and recognition models. The 2.5 model page says English only [step-audio-models] [step-realtime-api] [step-25-realtime].
- The realtime models share seven system voices. The API reference also accepts a cloned voice that the session model supports. [as-of 2026-12-22] For `stepaudio-2.5-realtime` the two pages disagree: the reference says to clone with `stepaudio-2.5-tts`, and the model page says only the seven listed IDs are valid. Whether 2.5 accepts a cloned ID is UNVERIFIED. The voice must be set before the model speaks and cannot change after. A value outside the list gives a 400 error [step-realtime-api] [step-25-realtime].
- On the realtime API, server VAD is off by default, with a silence setting of 100 ms [step-realtime-api].
- [as-of 2027-01-02] StepFun's lifecycle page lists retirements on 2026-07-08 (text, vision and image models) and 2026-10-10 (image models). For `stepaudio-2.5-realtime` it planned 2026-12-24, and for the preview ids of StepAudio 3 Realtime, Chat, Gen and Music 2026-12-31 (UTC+8) [step-lifecycle-jan2].
- [as-of 2027-01-02] The last two days have passed. StepFun's pages still speak of them in the future, and the release notice still says that the API takes both forms of each id. Whether the old ids still work is UNVERIFIED, so use `stepaudio-3-realtime` [step-release-jan2] [step-lifecycle-jan2].
- Artificial Analysis lists StepAudio 3 Realtime at 99.7% on speech reasoning and 98.9% on conversational dynamics, with 8.83 seconds to first audio [aa-s2s].

## Open questions

- Whether Step-Audio R1.1 (Realtime) can be selected through the API.
- Which languages the 2.5 model supports.
- The licence of the Step-Audio-EditX weights; the card states only the code licence.

## Sources

- [step-5-page] https://platform.stepfun.ai/docs/en/guides/models/step-5 (kind L, read 2026-12-22)
- [step-tts-page] https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-tts (kind L, read 2026-12-22)
- [step-tts-25] https://platform.stepfun.ai/docs/en/guides/models/stepaudio-2.5-tts (kind L, read 2026-12-22)
- [step-chat-api] https://platform.stepfun.ai/docs/en/api-reference/chat/chat-completion-create (kind L, read 2026-12-22)
- [step-messages-api] https://platform.stepfun.ai/docs/en/api-reference/chat/messages-create (kind L, read 2026-12-22)
- [step-responses-api] https://platform.stepfun.ai/docs/en/api-reference/responses/responses-create (kind L, read 2026-12-22)
- [step-plan-reasoning] https://platform.stepfun.ai/docs/en/step-plan/integrations/reasoning-api (kind L, read 2026-12-22)
- [step-5-preview-retirement] https://platform.stepfun.ai/docs/en/announcements/step-5-preview-retirement (kind L, read 2026-12-22)
- [step-speech-api] https://platform.stepfun.ai/docs/en/api-reference/audio/create-audio (kind L, read 2026-12-22)
- [step-ws-api] https://platform.stepfun.ai/docs/en/api-reference/audio/ws-audio (kind L, read 2026-12-22)
- [step-prompt-guide] https://platform.stepfun.ai/docs/en/guides/developer/prompt (kind L, read 2026-12-22)
- [step-5-blog] https://www.stepfun.com/step-5 (kind L, read 2026-12-22)
- [aa-step5] https://artificialanalysis.ai/models/step-5 (kind M, read 2026-12-22)
- [aa-tts] https://artificialanalysis.ai/text-to-speech (kind M, read 2026-12-22)
- [step-model-page-3] https://platform.stepfun.ai/docs/en/guides/models/stepaudio-3-realtime (kind L, read 2026-10-03)
- [step-25-realtime] https://platform.stepfun.ai/docs/en/guides/models/stepaudio-2.5-realtime (kind L, read 2026-10-03)
- [step-realtime-api] https://platform.stepfun.ai/docs/en/api-reference/realtime/chat (kind L, read 2026-12-22)
- [step-audio-models] https://platform.stepfun.ai/docs/en/guides/models/audio (kind L, read 2026-10-03, read again 2026-12-22)
- [step-pricing] https://platform.stepfun.ai/docs/en/guides/pricing/details (kind L, read 2026-12-22)
- [step-lifecycle] https://platform.stepfun.ai/docs/en/guides/model-migration (kind L, read 2026-12-22)
- [step-release] https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release (kind L, read 2026-12-22)
- [step-release-jan2] https://platform.stepfun.ai/docs/en/announcements/stepaudio-3-release (kind L, read 2027-01-02)
- [step-lifecycle-jan2] https://platform.stepfun.ai/docs/en/guides/model-migration (kind L, read 2027-01-02)
- [step-paper-3] https://arxiv.org/abs/2609.14005 (kind P, read 2026-10-03)
- [step-paper-25] https://arxiv.org/abs/2605.23463 (kind P, read 2026-10-03)
- [runtimewire-step] https://runtimewire.com/article/stepfun-stepaudio-3-five-audio-models (kind A, read 2026-10-03)
- [aa-s2s] https://artificialanalysis.ai/speech-to-speech (kind M, read 2026-10-03)
- [hf-editx] https://huggingface.co/stepfun-ai/Step-Audio-EditX (kind L, read 2026-10-04)
- [aa-step25tts] https://artificialanalysis.ai/text-to-speech/models/step-audio-2.5-tts (kind M, read 2026-10-04)
- [bb-blog2] https://breezeblue.ai/breeze-tts-2 (kind L, read 2026-10-04)
