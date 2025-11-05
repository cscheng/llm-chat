from vllm import LLM


def main():
    llm = LLM(
        "Qwen/Qwen2.5-0.5B-Instruct",
        max_model_len=2048,
    )

    messages = [
        {"role": "user", "content": "What is the capital of France?"},
    ]

    # https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/generation_config.json
    # https://docs.vllm.ai/en/latest/api/vllm/index.html#vllm.SamplingParams.max_tokens
    # sampling_params = llm.get_default_sampling_params()
    # sampling_params.max_tokens = None
    sampling_params = None

    outputs = llm.chat(messages, sampling_params=sampling_params, use_tqdm=False)

    for output in outputs:
        print(output.outputs[0].text)


if __name__ == "__main__":
    main()
