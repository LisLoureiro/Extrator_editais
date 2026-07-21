# CPA Checklist + E-mail diário

App único (Flask) que junta:
- o checklist detalhado do CPA Anbima (234 itens, 4 módulos) — mesma interface do arquivo original, mas agora com progresso salvo no servidor em vez de `localStorage`;
- um envio diário automático de e-mail com o **próximo tópico ainda não marcado como concluído**, seguindo a ordem do programa.

## Novidades desta versão

- **Contagem regressiva + ritmo diário**: defina a data da prova no banner do topo. O app calcula quantos tópicos por dia você precisa concluir pra zerar o checklist a tempo — e o e-mail diário passa a mandar esse número de tópicos (não só 1) quando o ritmo pede mais.
- **Aba "Resumo"** em cada módulo: um resumo didático curto (curadoria própria, não é cópia do texto oficial) pra orientar antes de entrar nos tópicos linha a linha.
- **Materiais e Questões agora são públicos pra ver, mas protegidos por PIN pra editar/apagar**: qualquer pessoa que adicionar um item escolhe um nome/apelido e um PIN (mín. 4 dígitos) na hora. Só esse PIN (ou o `ADMIN_PIN` do `.env`) autoriza editar ou remover aquele item depois — ninguém mexe no que não é seu.

## Estrutura

```
app.py                 → servidor Flask (rotas de página + API)
email_service.py        → lógica de "tópicos de hoje" + envio de e-mail
config_service.py         → data da prova + cálculo do ritmo diário
extras_service.py           → persistência das abas Materiais e Questões (com autor+PIN)
resumos.py                    → texto fixo da aba "Resumo" de cada módulo
seed_data.py                    → script que popula os Materiais/Questões iniciais
data/topics.json                 → os 234 tópicos (convertido do seu arquivo original)
data/progress.json                → progresso salvo (gerado automaticamente)
data/materials.json                → materiais cadastrados, por módulo
data/questoes.json                  → questões cadastradas, por módulo
data/config.json                     → data da prova configurada
templates/landing.html                → página inicial ("/")
templates/index.html                   → checklist ("/checklist")
requirements.txt
Dockerfile / docker-compose.yml
.env.example                             → copie para .env e preencha
```

## Páginas

- `/` — página inicial (a landing page que você mandou, com o CTA levando pro checklist real)
- `/checklist` — o checklist do CPA, com 3 abas por módulo: **Tópicos**, **Materiais** e **Questões**

As abas Materiais e Questões começam vazias de propósito — não inventei nenhum conteúdo. Cada módulo tem um formulário simples pra você ir cadastrando o que já tem (links de resumo, PDFs, questões de revisão com resposta escondida até clicar).

## Como rodar (Docker, igual seus outros projetos)

```bash
cp .env.example .env
# edite o .env com seu SMTP e horário de envio
docker compose up --build
```

Acesse http://localhost:5000

## Configurando o e-mail (Gmail)

1. Ative a verificação em duas etapas na sua conta Google.
2. Crie uma "senha de app" em https://myaccount.google.com/apppasswords
3. No `.env`:
   ```
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_USER=seuemail@gmail.com
   EMAIL_PASSWORD=<senha de app gerada>
   EMAIL_TO=seuemail@gmail.com
   SEND_HOUR=7
   SEND_MINUTE=0
   ```

Se preferir outro provedor (Outlook, um domínio próprio, Resend, etc.), só troca `EMAIL_HOST`/`EMAIL_PORT` — o resto do código não muda.

## Testando o envio sem esperar o horário agendado

Tem um botão **"Enviar e-mail de teste agora"** no topo da página — ele chama `/api/send-test-email`, que monta o e-mail com o tópico atual e envia de verdade. Útil pra validar as credenciais de SMTP antes de deixar rodando sozinho.

Também dá pra rodar direto no terminal:
```bash
docker compose exec cpa-app python email_service.py
```

## Como funciona o agendamento

O `app.py` usa `APScheduler` para agendar o job dentro do próprio processo Flask — não precisa de um serviço de cron separado. Isso significa que **o container precisa ficar rodando continuamente** (`restart: unless-stopped` já está configurado no compose) para o e-mail sair todo dia no horário.

- Rodando localmente no Windows: o Docker Desktop precisa estar aberto/o container ativo no horário do envio.
- Se quiser mais garantia de "sempre ligado" sem depender do seu PC estar aceso, esse mesmo `docker-compose.yml` sobe sem alterações no Railway (você já usa lá em outros projetos) — só configurar as variáveis de ambiente do `.env` como variáveis do serviço.

## Sistema de autor + PIN (Materiais e Questões)

Qualquer visitante vê tudo sem precisar de conta. Pra **adicionar** um material
ou questão, a pessoa preenche um nome/apelido e cria um PIN de pelo menos 4
dígitos — esse PIN fica guardado só como hash (nunca em texto puro). Pra
**editar ou apagar** depois, precisa informar esse mesmo PIN de novo.

Se você (ou quem administra o app) quiser poder gerenciar qualquer item, mesmo
sem lembrar o PIN original de cada um, defina `ADMIN_PIN` no `.env`. Esse PIN
mestre funciona em qualquer material/questão, de qualquer autor.

Os itens que vieram no `seed_data.py` (curadoria inicial) usam o PIN
`cpa2026` — troque isso ou apague esses itens e recadastre com seu próprio
PIN, se preferir manter controle total desde o início.

## Progresso

O progresso (quais itens estão marcados) fica em `data/progress.json`, persistido via volume Docker. Se quiser resetar tudo, use o botão "Zerar progresso" na interface, ou apague o conteúdo do arquivo (`{}`).

## Diferença em relação às versões anteriores

- A lista de tópicos usada é a **detalhada** (a do arquivo `.html` que você tinha, com todos os subitens) — a mesma granularidade da versão anterior, sem os agrupamentos resumidos da versão Lovable.
- Visual todo adaptado pra paleta/fontes (Baloo 2 + Inter, azul) da landing page que você enviou.
- Cada módulo agora tem 3 abas: Tópicos (checklist), Materiais (links/notas de estudo) e Questões (perguntas com resposta oculta até clicar) — as duas últimas você popula pelo próprio formulário na interface.
- Progresso vive no servidor (não mais no navegador), pra poder ser lido tanto pela interface quanto pelo e-mail diário.
- Banner "Hoje no e-mail" no topo mostra exatamente qual vai ser o próximo tópico enviado.
- Rota de e-mail de teste pra você validar a configuração de SMTP sem esperar o horário.

## Próximos passos possíveis (não incluídos ainda)

A landing page fala em "envie qualquer edital em PDF/DOCX e os tópicos são extraídos automaticamente" e numa galeria pública com outros editais — isso ainda não existe de verdade; por enquanto só o CPA está montado, e é feito manualmente. Se quiser, dá pra evoluir depois: upload de PDF + extração de tópicos, autenticação simples, e a galeria funcionando com múltiplos checklists.
