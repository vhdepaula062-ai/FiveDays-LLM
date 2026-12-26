"""Optional single-turn text inference. No tools and no automated execution."""
import argparse
from pathlib import Path
from verify_adapter import verify, BASE, REV, ROOT

def main():
    p=argparse.ArgumentParser(description="FiveDays experimental LoRA text preview")
    p.add_argument("--prompt",required=True)
    p.add_argument("--download-base",action="store_true",help="Explicitly authorize fetching the pinned public base model.")
    args=p.parse_args()
    if not 1<=len(args.prompt.strip())<=6000:p.error("Prompt must contain 1–6000 characters.")
    verify()
    import torch
    from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
    from peft import PeftModel
    if not torch.cuda.is_available():raise RuntimeError("This example requires a compatible CUDA GPU and sufficient memory. CPU/GGUF conversion is not included.")
    kwargs=dict(revision=REV,trust_remote_code=False,local_files_only=not args.download_base)
    tokenizer=AutoTokenizer.from_pretrained(BASE,**kwargs)
    quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type="nf4",bnb_4bit_use_double_quant=True,bnb_4bit_compute_dtype=torch.float16)
    model=AutoModelForCausalLM.from_pretrained(BASE,quantization_config=quant,device_map="auto",**kwargs)
    model=PeftModel.from_pretrained(model,str(ROOT/"adapter"),is_trainable=False)
    model.eval()
    text=tokenizer.apply_chat_template([{"role":"user","content":args.prompt}],tokenize=False,add_generation_prompt=True)
    inp=tokenizer(text,return_tensors="pt",add_special_tokens=False)
    if inp["input_ids"].shape[1]>4096:raise ValueError("Prompt exceeds the preview token budget.")
    inp={k:v.to(model.get_input_embeddings().weight.device) for k,v in inp.items()}
    with torch.inference_mode():
        output=model.generate(**inp,max_new_tokens=256,do_sample=False,pad_token_id=tokenizer.eos_token_id)
    print(tokenizer.decode(output[0,inp["input_ids"].shape[1]:],skip_special_tokens=True))
if __name__=="__main__":main()
