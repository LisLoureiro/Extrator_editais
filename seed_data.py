"""
Popula data/materials.json e data/questoes.json com os links pesquisados e
conferidos manualmente (só os que funcionam sem login/cadastro).
Rodar uma vez: python seed_data.py
"""

from extras_service import add_material, add_questao

MODULES = ["m1", "m2", "m3", "m4"]

# Autoria dos itens pré-cadastrados (curadoria inicial). O PIN aqui é só
# pra esses itens de partida — qualquer pessoa que adicionar um item novo
# escolhe o próprio nome e PIN na hora, direto pela interface.
SEED_AUTHOR = "Curadoria"
SEED_PIN = "cpa2026"

OFFICIAL_PD_URL = "https://www.anbima.com.br/data/files/6A/52/6F/A1/BED73910B07B2739B82BA2A8/Programa-Detalhado-CPA-ANBIMA.pdf"
TRANSICAO_URL = "https://www.anbima.com.br/data/files/D8/C3/01/9E/A0783910B07B2739B82BA2A8/Transicao-das-certificacoes-ANBIMA-E-book.pdf"
TOPINVEST_PLAYLIST = "https://www.youtube.com/playlist?list=PLER6jHH4LRx2HoPgLIzyjJCccP4e98QNc"
TOPINVEST_APOSTILA_ARTIGO = "https://www.topinvest.com.br/apostila-cpa/"
T2_AULA1 = "https://www.youtube.com/watch?v=JmaPBCA1BIw"
ANBIMA_CADERNO_QUESTOES = "https://www.anbima.com.br/data/files/DF/86/EE/B6/EB6F8910C03A3F89B82BA2A8/Caderno-de-questoes-CPA.pdf"
TOPINVEST_QUESTOES_PROVA = "https://simulados.topinvest.com.br/simulados/nova-cpa-2026/questoes-de-prova"

TOPINVEST_SIMULADO_MODULO = {
    "m1": "https://simulados.topinvest.com.br/simulados/nova-cpa-2026/iniciar/716",
    "m2": "https://simulados.topinvest.com.br/simulados/nova-cpa-2026/iniciar/717",
    "m3": "https://simulados.topinvest.com.br/simulados/nova-cpa-2026/iniciar/718",
    "m4": "https://simulados.topinvest.com.br/simulados/nova-cpa-2026/iniciar/719",
}

MODULE_LABEL = {
    "m1": "Módulo 1 — Estrutura e Dinâmica do SFN",
    "m2": "Módulo 2 — Produtos do Mercado Financeiro",
    "m3": "Módulo 3 — Relacionamento com o Cliente",
    "m4": "Módulo 4 — Inovação e Desenvolvimento de Mercado",
}


def seed_materials():
    for m in MODULES:
        add_material(
            m,
            title="Programa Detalhado oficial da CPA (Anbima)",
            author=SEED_AUTHOR,
            pin=SEED_PIN,
            url=OFFICIAL_PD_URL,
            note="Fonte primária deste checklist — bate item por item. PDF direto, sem cadastro.",
        )
        add_material(
            m,
            title="Curso CPA-20 GRATUITO [100% atualizado 2026] — playlist (TopInvest)",
            author=SEED_AUTHOR,
            pin=SEED_PIN,
            url=TOPINVEST_PLAYLIST,
            note="100 vídeo-aulas no YouTube, cobrindo o programa completo. Sem cadastro.",
        )
        add_material(
            m,
            title="Apostila gratuita CPA — artigo completo (TopInvest)",
            author=SEED_AUTHOR,
            pin=SEED_PIN,
            url=TOPINVEST_APOSTILA_ARTIGO,
            note="Artigo já traz os 4 blocos da prova detalhados. O PDF completo pede e-mail; o artigo em si não.",
        )

    # específico do módulo 1 (conteúdo da aula bate com Sistema Financeiro/Economia)
    add_material(
        "m1",
        title="Curso Gratuito CPA 2026 — Aula 1: Fluxo Circular da Renda (T2 Educação)",
        author=SEED_AUTHOR,
        pin=SEED_PIN,
        url=T2_AULA1,
        note="Primeira de uma série diária no YouTube, específica pra nova CPA (já tem mais de 10 aulas). Sem cadastro.",
    )
    add_material(
        "m1",
        title="E-book: transição das certificações Anbima (CPA-10/20/CEA → CPA/C-Pro R/C-Pro I)",
        author=SEED_AUTHOR,
        pin=SEED_PIN,
        url=TRANSICAO_URL,
        note="Contexto sobre a reforma de 2026. Sem cadastro.",
    )


def seed_questoes():
    for m in MODULES:
        add_questao(
            m,
            question=f"Caderno de Questões oficial da CPA (Anbima) — {MODULE_LABEL[m]}",
            author=SEED_AUTHOR,
            pin=SEED_PIN,
            answer=(
                "Documento oficial com 49 questões contextualizadas de múltipla escolha, "
                "com gabarito comentado, organizadas pelos códigos do Programa Detalhado "
                "(ex.: 1.1.2, 2.1.1.4.1). Direto da fonte regulatória, sem cadastro."
            ),
            url=ANBIMA_CADERNO_QUESTOES,
        )
        add_questao(
            m,
            question=f"Simulado gratuito — {MODULE_LABEL[m]} (TopInvest, Nova CPA 2026)",
            author=SEED_AUTHOR,
            pin=SEED_PIN,
            answer=(
                "848 questões grátis no total, divididas pelos 4 módulos da nova CPA. "
                "Não precisa login pra responder — só as explicações em vídeo são pagas."
            ),
            url=TOPINVEST_SIMULADO_MODULO[m],
        )

    add_questao(
        "m1",
        question="Banco de questões navegável, por módulo (TopInvest)",
        author=SEED_AUTHOR,
        pin=SEED_PIN,
        answer="Página com todas as questões da Nova CPA 2026 pra navegar uma a uma e ver a resposta certa, sem login. Dá pra filtrar por módulo na própria página.",
        url=TOPINVEST_QUESTOES_PROVA,
    )


if __name__ == "__main__":
    seed_materials()
    seed_questoes()
    print("Materiais e questões cadastrados com sucesso.")
