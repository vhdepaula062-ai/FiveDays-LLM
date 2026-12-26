# Histórico

## 1.0.1-preview — compatibilidade GGUF (2026-12-26)

- Mesmo adaptador V77; nenhuma alteração de pesos ou treinamento.
- Conversão F32 para GGUF LoRA: 112 tensores e 2.523.136 valores idênticos ao PEFT.
- Guia de instalação e uso textual em Windows e clientes compatíveis; inferência no runtime ainda pendente de validação.
- Evidência e hashes em GGUF-CONVERSION.json.

## 1.0.0-preview — V77 (2026-12-26)

- Adaptador LoRA de pesquisa V77, base Qwen2.5-Coder-7B-Instruct na revisão fixa.
- 91/128 acertos no benchmark sintético estrito; V75 anterior 89/128; retenção 84/112 sem regressão individual.
- Hashes e 112 tensores verificados; exemplo textual de teste, sem ferramentas. Integração externa, conversão GGUF e aplicações completas ainda não verificadas.
