# FiveDays LLM V1 Preview — instalação e uso

Esta versão é um **adaptador LoRA V77**, não um modelo-base completo. Use a base Qwen2.5-Coder-7B-Instruct compatível. O GGUF aqui preserva exatamente os 112 tensores do adaptador PEFT em F32, sem novo treinamento. Não disponibiliza ferramentas, agente, PC, navegador, MCP ou execução automática de código.

## 1. Baixar arquivos

1. Baixe o ZIP do [repositório FiveDays-LLM](https://github.com/vhdepaula062-ai/FiveDays-LLM) ou clone: `git clone https://github.com/vhdepaula062-ai/FiveDays-LLM.git`.
2. Para CPU/LLama.cpp, use `FiveDays-Qwen-Coder-V1-V77-LoRA-F32.gguf` (aprox. 10,1 MB).
3. Obtenha a base quantizada oficial [Qwen2.5-Coder-7B-Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/blob/main/qwen2.5-coder-7b-instruct-q4_k_m.gguf), 4,68 GB. Se já possui a mesma base, não baixe outra cópia. SHA-256 oficial do arquivo: `509287f78cb4d4cf6b3843734733b914b2c158e43e22a7f4bf5e963800894d3c`.
4. Confira `GGUF-CONVERSION.json` e os hashes. No Windows, use `Get-FileHash -Algorithm SHA256` para verificar cada arquivo escolhido.
5. Baixe o runtime CPU adequado ao seu sistema na [release oficial llama.cpp b10661](https://github.com/ggml-org/llama.cpp/releases/tag/b10661). Extraia o runtime em uma pasta de sua escolha; não precisa instalar o FiveDays Community Preview para testar o modelo.

## 2. Testar o modelo como texto (Windows)

Abra o PowerShell na pasta do runtime. Ajuste os caminhos dos dois arquivos para os que você realmente possui. Exemplo:

```powershell
.\llama-cli.exe -m 'D:\Modelos\qwen2.5-coder-7b-instruct-q4_k_m.gguf' --lora 'D:\FiveDays-LLM\FiveDays-Qwen-Coder-V1-V77-LoRA-F32.gguf' -ngl 0 -c 2048 -n 128 -p 'Responda somente em JSON: qual é o saldo de 1500 menos 300 centavos?'
```

A resposta é apenas texto; não execute respostas geradas. Se memoria ou carregamento falhar, reduza o contexto e feche outros modelos manualmente. O arquivo GGUF do adaptador não pode ser aberto sozinho como um modelo de 10 MB: exige a base de 7B.

## 3. Uso opcional em clientes compatíveis de conversa

Quem preferir usar um cliente que aceita um servidor local de inferência pode iniciar o runtime oficial explicitamente em loopback. O exemplo abaixo desativa o modo agente e mantém a saída como texto. Escolha uma chave local forte e não a publique; substitua o exemplo antes de iniciar. Não habilite ferramentas, MCP, shell, acesso a arquivos ou navegador.

```powershell
.\llama-server.exe -m 'D:\Modelos\qwen2.5-coder-7b-instruct-q4_k_m.gguf' --lora 'D:\FiveDays-LLM\FiveDays-Qwen-Coder-V1-V77-LoRA-F32.gguf' --alias FiveDays-LLM-V1 --host 127.0.0.1 --port 8087 --api-key 'SUBSTITUA_POR_CHAVE_LOCAL' --no-agent --skip-chat-parsing -ngl 0 -c 2048
```

No cliente de **conversa textual** com API compatível, selecione o provedor local, o endpoint `http://127.0.0.1:8087/v1` e o modelo `FiveDays-LLM-V1`. Use a chave escolhida somente na sua máquina. Desative quaisquer recursos de execução de ferramentas e envie apenas perguntas de texto, sem arquivos privados. Feche o servidor com Ctrl+C ao terminar. Não exponha a porta para outros computadores.

- OpenCode: a documentação oficial descreve provedores locais/personalizados em [Models](https://opencode.ai/docs/models/). A compatibilidade da V1 no OpenCode ainda não foi certificada; use apenas conversa textual sem execução. Não é necessário reinstalar o OpenCode para testar em outro cliente.
- Clientes que aceitam LoRA GGUF: podem testar com o mesmo modelo-base e adaptador, mas o suporte a adaptador separado depende da versão. Se não houver suporte, use o runtime oficial em modo texto.
- ChatGPT/Dots, Codex, OpenBot e outras plataformas: a disponibilidade de um modelo personalizado depende das interfaces oficialmente oferecidas por cada aplicativo; a V1 não instala o modelo dentro de qualquer serviço na nuvem nem concede ao modelo ferramentas desse aplicativo.
- PEFT/Transformers: o adaptador original continua em `adapter/`. Veja README.md e `chat_text.py` para o exemplo em GPU CUDA; não utilize o exemplo CUDA se seu computador não possui GPU compatível.

A conversão GGUF foi validada estruturalmente com 112 tensores e os 2.523.136 valores idênticos ao PEFT. Os resultados de qualidade da V77 são os do Kaggle: 91/128 no benchmark sintético estrito, sem regressão individual. Não é promessa de produção de softwares completos, nem de suporte universal. Registre testes e limitações no [repositório de relatórios](https://github.com/vhdepaula062-ai/FiveDays-Community-Training-Reports).
