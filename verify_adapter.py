"""Verify the experimental V1 artifact without model execution or network access."""
from pathlib import Path
import json, hashlib, struct, array, math

ROOT=Path(__file__).resolve().parent
BASE="Qwen/Qwen2.5-Coder-7B-Instruct"
REV="c03e6d358207e414f1eca0bb1891e29f1db0e242"

def verify():
    m=json.loads((ROOT/"manifest.json").read_text("utf-8"))
    assert m["base_model"]==BASE and m["base_revision"]==REV
    assert m["status"]=="experimental_candidate_not_promoted"
    allowed={"adapter/adapter_model.safetensors","adapter/adapter_config.json","LICENSE-BASE.txt"}
    assert set(m["artifact_files"])==allowed
    for name,expected in m["artifact_files"].items():
        path=ROOT/name
        assert not path.is_symlink() and path.is_file()
        assert hashlib.sha256(path.read_bytes()).hexdigest()==expected
    config=json.loads((ROOT/"adapter/adapter_config.json").read_text("utf-8"))
    assert config["base_model_name_or_path"]==BASE
    assert config["peft_type"]=="LORA" and config["r"]==8 and config["lora_alpha"]==16
    assert set(config["target_modules"])=={"q_proj","v_proj"}
    raw=(ROOT/"adapter/adapter_model.safetensors").read_bytes()
    size=struct.unpack("<Q",raw[:8])[0]
    assert 0<size<1000000 and 8+size<len(raw)
    h=json.loads(raw[8:8+size]);tensors=0;values=0
    for name,meta in h.items():
        if name=="__metadata__":continue
        assert meta["dtype"]=="F32"
        lo,hi=meta["data_offsets"]
        assert 0<=lo<hi<=len(raw)-8-size
        a=array.array("f");a.frombytes(raw[8+size+lo:8+size+hi])
        assert len(a)==math.prod(meta["shape"]) and all(math.isfinite(x) for x in a)
        tensors+=1;values+=len(a)
    assert tensors==112 and values==2523136
    return {"model":m["name"],"base":BASE,"revision":REV,"tensors":tensors,"values":values,"state":"integrity_verified","inference_tested_here":False}

if __name__=="__main__":print(json.dumps(verify(),indent=2))
