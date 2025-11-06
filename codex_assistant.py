from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "anthropic/codex"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

def generate_code(prompt):
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

if __name__ == "__main__":
    prompt = input("Enter your coding prompt: ")
    code = generate_code(prompt)
    print("Generated Code:")
    print(code)
