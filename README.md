[Português](README.md)　/　[English](README.en.md)　/　[Español](README.es.md)

# DU_CONTRA

**Seu projeto está pronto? Então aguenta uma segunda opinião.**

DU_CONTRA é uma skill de revisão que procura exclusivamente pontos negativos. Compara o que você pediu com o que recebeu, mostra onde falha e explica como corrigir e testar. Serve para código, animações, interfaces, planos e trabalhos feitos por pessoas ou IA. O sarcasmo fica por conta da casa. A crítica precisa de evidência.

> “Você pediu exportação offline e o único botão chama um servidor. Que porra de modo offline é esse? Gere o arquivo no aparelho. Corte a internet, crie um registro novo e confira se ele aparece no arquivo exportado.”

## Escolha o formato

[**Baixar ZIP da skill em português**](https://github.com/dlucasluna/DU_CONTRA/raw/refs/heads/main/downloads/du-contra-pt-BR.zip)　·　[**Texto para copiar**](downloads/du-contra-pt-BR.md)　·　[SKILL.md](skills/pt-BR/du-contra/SKILL.md)

## Instalação nos aplicativos

### Claude

Se sua conta permite skills personalizadas, abra **Personalizar → Skills → + → Criar skill**. Envie o ZIP em português pelo botão de upload e ative a DU_CONTRA. Use o ZIP do idioma, não o ZIP do repositório inteiro. Se o recurso estiver indisponível, cole o texto portátil no chat.

### Gemini

No [Gemini](https://gemini.google.com/), abra **Gems → Novo Gem**. Dê o nome DU_CONTRA, cole o conteúdo de **Texto para copiar** nas instruções e salve. Abra o Gem e forneça o projeto.

### ChatGPT

Abra **Texto para copiar**, copie o conteúdo inteiro e cole no início da conversa. Para reutilizar, salve o texto nas instruções de um projeto se essa opção estiver disponível. Anexe o trabalho e informe o objetivo original.

## Codex · Claude Code · Gemini CLI

Instalação local com Git e Python 3.9 ou superior. O instalador só copia a skill escolhida. Não pede chaves, não instala dependências e recusa sobrescrever uma pasta existente.

```sh
git clone https://github.com/dlucasluna/DU_CONTRA.git
cd DU_CONTRA
```

Execute **só a linha do aplicativo desejado**. No Windows, substitua `python3` por `py -3` ou `python`. Escolha apenas um idioma por aplicativo.

```sh
python3 install.py codex pt-BR
python3 install.py claude pt-BR
python3 install.py gemini pt-BR
```

**Sem Python** — Extraia o ZIP do idioma e coloque a pasta `du-contra` no caminho correspondente abaixo. `~` representa sua pasta pessoal. O arquivo `SKILL.md` fica diretamente dentro de `du-contra`.

| CLI | Pasta pessoal | Ativação ou verificação |
|---|---|---|
| Codex | `~/.agents/skills/du-contra/` | `$du-contra` |
| Claude Code | `~/.claude/skills/du-contra/` | `/du-contra` |
| Gemini CLI | `~/.gemini/skills/du-contra/` | `/skills list` |

Reabra o aplicativo. No Codex ou Claude Code, use o comando da última coluna e descreva o trabalho. No Gemini CLI, confira a lista e peça uma análise com DU_CONTRA. O Gemini CLI também pode descobrir a instalação do Codex. Evite uma segunda cópia se ela já aparecer. Para trocar idioma, atualizar ou desinstalar, primeiro mova somente a pasta da skill para fora do diretório de skills. Depois instale a versão desejada, se for o caso.

## Teste de um minuto

> DU_CONTRA, o limite era 20 horas. O plano prevê 8 horas de pesquisa, 9 de execução e 6 de revisão. O fornecedor diz que cabe. O que está errado e como eu verifico a correção?

A revisão deve identificar **23 horas, 3 acima do limite**. Um nome de projeto não dá acesso a conversas privadas. Compartilhe apenas material autorizado, sem credenciais. A instalação foi testada em pastas temporárias. A resposta pode variar conforme o modelo e a plataforma.

## Gerar os pacotes e executar os testes

```sh
python3 package_skill.py
python3 -m unittest discover -s tests -v
```

### Documentação oficial

[Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills) · [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [Gemini Gems](https://support.google.com/gemini/answer/15146780)

---
**DU_CONTRA** · [Lucas Luna](https://github.com/dlucasluna)
