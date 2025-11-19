from llama_cpp import Llama


def init_model():
    llm = Llama(
        model_path="./model/openhermes-2.5-mistral-7b.Q4_K_M.gguf",
        n_ctx=4096,
        n_threads=8,
        n_batch=512
    )

    return llm

