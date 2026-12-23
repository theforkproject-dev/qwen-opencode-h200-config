# Glimmer 1.5 BF16 qualification candidate

Test-only configuration for one confidential H200. This branch is not a default model selection or a production qualification. Fixed public model revision, original unquantized weights, BF16 runtime with auto cache matching dtype, full model, no speculative drafter. Text-only API, 1,048,576 total tokens configured, 32,768 maximum output. See vllm-args.json. Two generation slots do not guarantee two simultaneous full-length requests.

The existing compatibility volume and unused adapter pack maintain the endorsed platform layout. The adapter is not supplied to the model container. No merge. Prior model code elsewhere in the repository is not used. Public key digest and variable names are inherited from the existing lab gateway. Closed application egress, nondebug, confidential GPU, exact authenticated application routes. No private data or live tools.
