# Giro Solto • AutoClip na nuvem

Protótipo gratuito de geração de cortes verticais a partir de vídeos ou lives **já disponíveis** no YouTube, com autorização de uso.

## Como executar

1. Abra a aba **Actions** deste repositório.
2. Selecione **Gerar cortes na nuvem** e **Run workflow**.
3. Cole o link de uma live finalizada ou vídeo autorizado.
4. Escolha a quantidade de cortes e inicie.
5. Ao terminar, abra a execução e baixe o artefato **cortes-verticais** (ZIP).

O processamento acontece no GitHub Actions, sem precisar deixar seu PC ligado. Está sujeito aos limites do GitHub e às restrições de acesso do YouTube. Lives ainda em andamento podem falhar.

## O que funciona nesta primeira versão

- Download via yt-dlp, FFmpeg, cortes MP4 verticais 9:16.
- Execução manual na nuvem.
- Arquivos disponíveis como artefatos por 3 dias.

## O que AINDA NÃO está implementado

- Transcrição Whisper, seleção por IA, legendas embutidas e ranking de potencial viral.
- Buscar automaticamente a próxima live.
- Publicação automática no TikTok ou Instagram.
- Garantia de viralização.

**Importante:** a versão inicial distribui cortes ao longo do vídeo; não identifica os melhores momentos. Revise cada corte antes de publicar. Não inclua senhas, cookies ou tokens no repositório, especialmente enquanto estiver público. Não envie material sem autorização.

## Próximas etapas

Testar o fluxo com uma live autorizada; depois adicionar seleção por transcrição e integrações de publicação, respeitando permissões e limites gratuitos.
