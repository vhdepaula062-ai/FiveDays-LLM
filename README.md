# FiveDays LLM V1 Preview

Adaptador experimental do projeto FiveDays REA, derivado do checkpoint de pesquisa V77. **Não é uma promoção dos pesos oficiais** nem o aplicativo FiveDays completo.

## Modelo e compatibilidade

- Base: Qwen/Qwen2.5-Coder-7B-Instruct, revisão c03e6d358207e414f1eca0bb1891e29f1db0e242, licença Apache-2.0. Consulte [modelo original](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) e LICENSE-BASE.txt.
- Adaptador PEFT LoRA rank 8, alpha 16, q_proj e v_proj. Arquivos reais em adapter/; os pesos completos da base não estão incluídos. O adaptador exige essa base, não outro modelo.
- O tokenizer deve vir da revisão original indicada. O manifesto registra hashes e avaliação.
- Este pacote serve para inferência textual e avaliação controlada. Não expõe PC, motor, shell, navegador, MCP ou ferramentas. O formato GGUF LoRA está disponível, com conversão estrutural verificada. O uso em clientes externos ainda não foi certificado. Veja [instalação e compatibilidade](INSTALACAO.md).
- [FiveDays Community Preview (aplicativo)](https://github.com/vhdepaula062-ai/FiveDays-REA-Community-Preview) · [Relatórios comunitários](https://github.com/vhdepaula062-ai/FiveDays-Community-Training-Reports).

## Evidência V77

Nas mesmas 128 questões sintéticas de resposta estruturada: base 0/128 pelo critério JSON exato deste benchmark, checkpoint anterior 89/128, V77 91/128. A retenção fixa de 112 questões manteve 84/112 sem perder nenhuma resposta previamente correta; finanças inéditas 5→7/16. A rodada utilizou 64 passos reais, 80 oráculos de referência e 112 tensores finitos. Isso NÃO é um benchmark universal, nem significa que o modelo-base não saiba programar. Não comprova geração de aplicativos completos ou compilação de EXE.

A publicação experimental preserva a versão de pesquisa e não modifica os pesos oficiais. Cada nova versão precisa de avaliação independente, testes inéditos, retenção, licença e aprovação do mantenedor. Nenhuma atualização automática de pesos.

## Usar para avaliação de texto

O backend usado no treinamento foi Transformers + PEFT, com Qwen na revisão fixa, quantização NF4 e GPU T4 x2. Use um ambiente separado compatível; confira requisitos de memória (7B não cabe confortavelmente em todo PC). Instale dependências de fontes oficiais em um ambiente Python suportado. Execute primeiro verify_adapter.py, que apenas lê/valida os hashes e tensores, sem carregar a base. O exemplo chat_text.py usa uma única pergunta textual e não executa código, comandos, ferramentas, arquivos externos nem agentes. O download da base é separado e explícito. A execução desse exemplo em máquinas dos membros e a integração com clientes externos ainda precisam de validação.

Não compartilhe dados privados ou faça execução automática de respostas geradas. Revise o código proposto e use testes controlados.

### Exemplo de uso (GPU CUDA compatível; ainda não validado em Windows)
1. `python verify_adapter.py`
2. Em um ambiente separado com dependências oficiais, `python chat_text.py --prompt "Explique a diferença entre uma lista e um conjunto."`
3. Se a base ainda não estiver no cache, use `--download-base` somente após conferir GPU, espaço em disco e aceitar o download. Nenhum serviço é iniciado e nenhum código gerado é executado.

## Versões futuras

A versão 1.0.0-preview é o ponto de partida público para testes. As próximas tags manterão o histórico, a revisão da base e os resultados de avaliação, com comparação sem regressões. Relate limitações e resultados no repositório comunitário de relatórios; não substitua o adaptador por checkpoints não verificados.

## Direitos e atribuição

A licença Apache-2.0 da base Qwen está preservada em LICENSE-BASE.txt. Os pesos completos da base não são distribuídos aqui. O adaptador experimental, seus metadados e os exemplos deste repositório são disponibilizados para avaliação comunitária; qualquer outra licença específica para o projeto será definida pelo mantenedor.
