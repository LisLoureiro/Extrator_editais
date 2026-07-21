"""
Resumos por módulo, exibidos na aba "Resumo" do checklist.

Conteúdo estático, escrito de forma própria e concisa, cobrindo os mesmos
grandes temas do programa oficial da CPA — não é cópia do texto da Anbima
(que fica linkado nos Materiais de cada módulo, pra quem quiser o
detalhamento item a item). Aqui é só o mapa geral pra orientar o estudo.
"""

RESUMOS = {
    "m1": """
<p><strong>Peso na prova: 20%.</strong> Esse módulo é a "planta baixa" do mercado
financeiro: quem regula, quem fiscaliza, quem opera, e como a economia e a
matemática financeira sustentam tudo isso.</p>

<p><strong>Órgãos e participantes.</strong> CMN normatiza (não fiscaliza), Bacen
executa a política monetária e cambial e supervisiona bancos, CVM regula o
mercado de valores mobiliários, SUSEP cuida de seguros/previdência aberta e
PREVIC de previdência fechada (fundos de pensão). Depois vêm os operadores
(bancos, cooperativas, corretoras, fintechs, B3, seguradoras) e os
autorreguladores (Anbima, Apimec, Planejar, Ancord) — a Anbima é quem
escreve o programa dessa própria prova.</p>

<p><strong>Política econômica.</strong> Fluxo circular da renda liga famílias,
empresas, governo e mercado. Política fiscal = gastos e receitas do
governo. Política monetária = Bacen usando Selic, compulsório e open market
pra controlar inflação (meta de inflação, Copom). Política cambial = regime
flutuante do real, PTAX, swap cambial. Vale saber de cor: PIB, IPCA, IGP-M,
taxa de desemprego, Selic, CDI, TR — e como um afeta o outro.</p>

<p><strong>Matemática financeira.</strong> A parte mais temida, mas cai de forma
conceitual: juros simples vs. compostos, taxa nominal vs. real (Fisher),
VP/VF/VPL, TIR, custo de oportunidade, CMPC, duration, SAC vs. Price. Não
precisa decorar fórmula complicada — precisa entender o que cada conceito
representa e quando ele aparece num produto real (ex.: duration mede
sensibilidade a juros, TIR é a taxa que zera o VPL).</p>

<p><strong>Regulação e infraestrutura.</strong> SPB/SPI (pagamentos), Selic
(liquidação de títulos públicos), clearing houses, Basileia (capital e
liquidez dos bancos), classificação de investidores (qualificado,
profissional, não-residente) e o Código de Distribuição da Anbima
(suitability, KYC, publicidade) — esse último reaparece com força no
Módulo 3.</p>
""",
    "m2": """
<p><strong>Peso na prova: 40% — o módulo mais pesado.</strong> É onde ficam os
produtos que você vai efetivamente explicar e recomendar pra um cliente.</p>

<p><strong>Renda fixa.</strong> Títulos públicos (LTN, LFT, NTN-B e as
variações do Tesouro Direto), títulos bancários (CDB, LCI, LCA, LCD),
debêntures, CRI/CRA e poupança. Pra cada um, pense em três eixos: quem
emite, se tem garantia do FGC, e como é tributado (tabela regressiva de
IR, IOF nos primeiros 30 dias). Poupança é o único totalmente isento de
IR pra pessoa física.</p>

<p><strong>Renda variável.</strong> Ações ordinárias vs. preferenciais, IPO,
mercado primário vs. secundário, eventos corporativos (dividendos, JCP,
bonificação, desdobramento/grupamento), governança corporativa (Novo
Mercado, tag along) e tributação (15% normal, 20% day trade, isenção até
R$ 20 mil/mês). O COE mistura renda fixa e derivativos e não tem FGC.</p>

<p><strong>Fundos de investimento.</strong> A Resolução CVM 175 trocou a lógica
de "condomínio único" por classes e subclasses dentro do mesmo fundo.
Saiba a diferença entre administrador (compliance) e gestor (decide onde
investe), os tipos de FIF (renda fixa, ações, cambial, multimercado,
FI-Infra) e a tributação (come-cotas semestral + IR no resgate). FIIs têm
lógica própria: negociam na bolsa, distribuem dividendos isentos de IR
pra PF (com regras) e se dividem em fundos de tijolo, papel ou híbridos.</p>

<p><strong>Previdência, financiamento, bancário e seguros.</strong> PGBL
deduz do IR na declaração completa (bom pra quem tem renda tributável
alta); VGBL tributa só o rendimento. Regime regressivo compensa quem
pensa em prazo longo, progressivo quem pensa no curto. No crédito, saiba
diferenciar CDC, consignado, cheque especial e financiamento pelo custo e
pela garantia. Nos serviços bancários, PIX e tarifas costumam aparecer em
questões de caso concreto. Seguros de vida (inteira, temporário,
tradicional) e patrimoniais completam o módulo.</p>
""",
    "m3": """
<p><strong>Peso na prova: 30%.</strong> Esse módulo testa se você sabe aplicar
tudo dos módulos 1 e 2 na hora de atender alguém de verdade — com ética e
dentro da regulação.</p>

<p><strong>Finanças pessoais.</strong> Ciclo de vida do investidor
(acumulação → crescimento → preservação → distribuição de renda), reserva
de emergência (meses de despesas essenciais, em ativo líquido), balanço
patrimonial pessoal (ativos − passivos = patrimônio líquido) e as etapas
do planejamento financeiro (diagnóstico → plano → implementação →
monitoramento).</p>

<p><strong>Perfil do investidor e suitability.</strong> Conservador,
moderado, arrojado — e a regra de ouro: nunca recomendar um produto
incompatível com objetivo, situação financeira ou conhecimento do
cliente, mesmo que ele insista. O Código de Distribuição da Anbima
formaliza isso: conheça seu cliente (KYC), documente, reavalie a cada 24
meses.</p>

<p><strong>Ética e conduta.</strong> Os nove princípios éticos da
certificação, gestão de conflitos de interesse (relações pessoais,
incentivos), e as técnicas de atendimento (escuta ativa, personalização,
gerenciamento de expectativas). Isso é testado com estudos de caso, não
com decoreba.</p>

<p><strong>PLDFT, LGPD e crimes contra o mercado.</strong> PLDFT = prevenção
à lavagem de dinheiro (COAF, comunicação de operações suspeitas em até 24h,
sem avisar o cliente). LGPD = base legal pra tratar dados, mas com exceção
quando há obrigação legal (como a própria comunicação ao COAF). Por fim,
os crimes específicos: insider trading (primário/secundário), manipulação
de mercado, front running, spoofing, layering — vale entender a diferença
entre cada um, porque a prova gosta de trocar as definições nas
alternativas erradas.</p>
""",
    "m4": """
<p><strong>Peso na prova: 10% — o menor módulo, mas o mais novo e o que mais
muda de ano pra ano.</strong> Reúne tudo que é tendência recente no
mercado financeiro.</p>

<p><strong>ESG.</strong> Environmental, Social, Governance. Saiba
diferenciar um fundo que só usa ESG como filtro complementar de um Fundo
de Investimento Sustentável (IS) de verdade — que tem política formal,
critérios documentados e supervisão ativa. CVM 175 (art. 49) e a
autorregulação da Anbima entram aqui.</p>

<p><strong>Cripto e DeFi.</strong> Blockchain como base técnica; smart
contracts como "contratos que se executam sozinhos"; DeFi como alternativa
às finanças tradicionais (sem intermediário central); tokenização como
forma de representar qualquer ativo (imóvel, obra de arte) em blockchain.
Novas estruturas de mercado: NFT, stablecoins, ETF de bitcoin, e o DREX
(moeda digital do Banco Central, ainda em desenvolvimento).</p>

<p><strong>Open Finance / Open Investment / Open Insurance.</strong> A ideia
central é: com autorização do cliente, os dados financeiros dele podem
circular entre instituições, dando uma visão mais completa do perfil de
risco real (e não só o que uma instituição vê isoladamente). Isso não
acontece automaticamente — sempre exige consentimento explícito.</p>

<p><strong>IA e fintechs.</strong> IA generativa vs. "regenerativa" (termo
novo do próprio edital), chatbots e assistentes virtuais no atendimento.
Fintechs operam em sandbox regulatório (BCB/CVM), têm relação direta com
Open Finance, e o módulo termina em meios de pagamento (arranjo,
adquirente, sub-adquirente).</p>
""",
}


def get_resumo(module_id):
    return RESUMOS.get(module_id, "<p>Resumo ainda não disponível para este módulo.</p>")
