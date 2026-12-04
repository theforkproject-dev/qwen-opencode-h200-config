# Qwen4 on one confidential H200

Candidate v0.0.6, December 4, 2026. Deployment configuration, not a claim of passed live qualification.

Replaces the prior Qwen3.8 OpenCode specialist on the same allocated GPU. Original Qwen/Qwen4-35B-A3B BF16 weights, revision849378c8db0d4537b7c6731738147378729d8920, native tokenizer and Qwen4 reasoning/tool parsers, TP1, native NVFP4 KV and FP8 indexer caches, MTP3, 262144 total context, 32768 maximum output allowance, eight active slots. Context/output share the context budget. No old LoRA merge or specialist tokenizer is used.

Pinned Linux amd64 runtime image sha256:5db74326d369be645e368454e81e0fd46e5bc0b383996254838bd776ebcd88ae contains vLLM0.1.dev26393+gf247de72b, Torch2.14.0+cu132, Transformers5.24.1, tokenizers0.23.3, safetensors0.8.0 and tiktoken0.14.0. It is the official Qwen4 serving image, not a standard vLLM release-number claim.

Weights are mounted read-only with dm-verity integrity. Their modelpack root is measured in the enclave configuration. HF remote tokenizer code is pinned by that same package; no runtime WAN downloads. Text-only gateway rejects media/remote URLs and unapproved top-level fields. Server serves only the new model ID qwen4-35b-a3b; no silent legacy alias or hosted fallback. Clients must be explicitly updated.

Reasoning modes none/low/high/xhigh are forwarded through the native renderer (none maps to tokenizer off); assistant reasoning is preserved across tool turns. Conflicting arbitrary template overrides are refused. Defaults are none with temperature0.7/top_p0.8/top_k20; reasoning modes use1.0/0.95/20. No default presence penalty is injected; controlled quality runs explicitly use temperature0. No hidden prompt modification or false success reason shim.

Security: native confidential GPU mode, nondebug, no CVM administrator, no host IPC or privileged container. Closed application egress, isolated unpublished backend, exact-route SHA256 bearer verification with no raw credential in config. Real credentials stay in the separate Perimeter. No request/output/delta logging; only static content-free qualification data and selected numeric engine metrics. Authentication alone is not attestation: each release requires fresh CPU/workload/TLS and independent GPU appraisal before client use.

UVA is deliberately disabled for confidential GPU compatibility. The pinned Qwen4 implementation has a native host-memory row staging fallback for CPU-offloaded n-gram embeddings; it must be validated live. Autotuning is enabled initially for performance; startup may be longer.

Platform:16CPU/128GiB, six-disk layout. One unused existing qwen-adapter read-only modelpack remains declared solely to preserve the previously endorsed hardware disk count along with the locked/unformatted shape-compat volume. It is not mounted in the model container, loaded, or merged. The original v0.0.5 release and modelpacks remain rollback. Historical merge.py/test_merge.py describe that old release only.

Offline preparation: exact image gateway16 tests, native tokenizer control-token/data separation and effort/history checks, CLI schema parse with a clearly labeled CPU-only shim. These are not CUDA serving or workload acceptance. Complete evaluation and tuning records belong in the operator's model-qualification report/runbook. No customer/private-data or universal operator-blind readiness is implied.
