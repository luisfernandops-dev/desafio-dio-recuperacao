# Desafio DIO | Ransomware, keylogger e recuperação de dados

Projeto de Luis Fernando Pereira da Silva para o desafio de cibersegurança Santander e DIO. A entrega adota a modalidade de documentação, com um teste prático de recuperação em Python e dados fictícios.

## Ransomware

O ransomware pode tornar arquivos indisponíveis por criptografia e usar uma mensagem de resgate para pressionar a vítima. No laboratório, a recuperação usa Fernet. Uma amostra já criptografada e sua chave de demonstração permitem validar a recuperação preservando a amostra original.

Durante o exercício, o erro `InvalidToken` apareceu ao tentar processar arquivos em estados diferentes. A verificação mostrou que `senhas.txt` já estava legível e que a chave disponível rejeitava o outro arquivo da pasta de trabalho. O ZIP original continha uma cópia legível, recuperável como backup. Essa cópia e a descriptografia da amostra deste projeto são evidências de processos distintos.

## Keylogger

Um keylogger registra eventos de teclado e pode expor senhas, mensagens e outros dados sensíveis. Em um cenário de ameaça, esses registros podem ser gravados localmente ou transferidos para fora do computador. O envio por e-mail estudado no curso é um exemplo de saída desses dados. A execução em segundo plano pode dificultar a percepção pelo usuário.

Neste projeto, o keylogger foi documentado como cenário de estudo. Para analisar o cenário do ponto de vista defensivo, os sinais de interesse incluem processos desconhecidos executados em segundo plano, arquivos de log inesperados e conexões de saída fora do padrão. Esses sinais precisam ser investigados em conjunto.

## Prevenção e resposta

| Medida | Aplicação |
|---|---|
| Antivírus ou EDR | Monitorar processos e investigar alterações em massa de arquivos ou comportamentos suspeitos. |
| Firewall | Restringir conexões de saída de aplicações que não precisam de acesso à rede e revisar conexões inesperadas. |
| Sandboxing | Isolar atividades de análise em ambiente descartável com amostras fictícias. |
| Conscientização | Treinar a equipe para reconhecer anexos inesperados e verificar a origem de programas antes de executá-los. |
| Backups | Manter cópias com histórico e testar a restauração regularmente. |
| Resposta | Isolar o equipamento afetado, preservar evidências e recuperar dados a partir de cópias verificadas. |

## Reproduzir a recuperação

Abra esta pasta no VS Code e execute no PowerShell:

```powershell
python -m pip install -r requirements.txt
python .\descriptografar.py
```

Compare `dados_restaurados.txt` com `amostras/texto_esperado.txt`. O arquivo criptografado deve permanecer intacto. O programa preserva uma saída que já exista. A chave incluída pertence exclusivamente à amostra fictícia.

## Estrutura

- `descriptografar.py` — recupera a amostra para um arquivo separado.
- `requirements.txt` — dependência do laboratório.
- `amostras/` — arquivo criptografado, chave de demonstração e texto esperado.
