"""Dados do currículo (Lattes) e do portfólio exibidos no README.

Edite as listas abaixo quando o Lattes mudar: o push dispara o workflow, que
reescreve os blocos <!-- auto:... --> do README e redesenha a linha do tempo.
Telefone, endereço e e-mail pessoal ficam de fora de propósito: o README é público.
"""

LATTES = "http://lattes.cnpq.br/9693803343170549"
ORCID = "https://orcid.org/0009-0007-4614-9029"


def mes(ano: int, numero: int) -> float:
    """Início de um mês como fração do ano, para a linha do tempo (jun/2024 = mes(2024, 6))."""
    return ano + (numero - 1) / 12

# A história contada na seção Trajetória: (período, título, texto)
HISTORIA = [
    ("2019 a 2024", "Eletrônica antes de tudo",
     "Comecei pelo hardware. No curso Ubatubasat, na EM Pres. Tancredo de Almeida Neves, fiz seis módulos em seis anos, "
     "da eletrônica básica à programação, somando 540 horas. Foi ali que aprendi a olhar para o que existe por baixo do software."),
    ("2021 a 2025", "A matemática como treino de raciocínio",
     "Em 2021 veio a Medalha de Bronze na 16ª OBMEP. De 2022 a 2025, participei de quatro edições seguidas do PIC-OBMEP, "
     "no IMPA, com bolsa do CNPq, estudando análise combinatória, teoria dos números e geometria. No caminho, somei três "
     "Menções Honrosas na OBMEP e uma na Olimpíada Mandacaru."),
    ("2023 a 2025", "Do ensino técnico ao primeiro trabalho",
     "Enquanto cursava o Ensino Médio Integrado ao Técnico em Informática, entrei como estagiário de TI na FUNDART e logo virei "
     "o único responsável técnico local: suporte a 40 a 50 funcionários, manutenção de 37 a 40 computadores, redes, "
     "cabeamento e recuperação de sistemas com falha crítica. Também automatizei os empréstimos da Biblioteca Municipal e "
     "ajudei a preparar a contratação do sistema definitivo em nuvem."),
    ("Desde 2024", "A GBM e os primeiros clientes",
     "Em setembro de 2024 comecei a atender como consultor de TI pela GBM Marketing Digital. Já são cerca de 40 pequenas "
     "empresas e profissionais em São Sebastião e Ubatuba, com suporte, domínio, DNS, e-mail, sites publicados com HTTPS "
     "e dashboards de indicadores."),
    ("Desde 2026", "Fatec, pesquisa e comunidade",
     "Entrei em Análise e Desenvolvimento de Sistemas na Fatec São Sebastião e passei a unir código e impacto público: pesquisa "
     "em integração segura e resiliente de dados de saúde, extensão em inclusão digital e o 1º lugar na 1ª Litoral Game Jam."),
    ("Próximo passo", "Segurança ofensiva",
     "Busco estágio ou vaga júnior em Segurança da Informação e Infraestrutura de TI. O destino é a segurança ofensiva, "
     "Red Team e Pentest, e é para lá que direciono os meus estudos."),
]

# (período, cargo, instituição, explicação, [atividades])
EXPERIENCIA = [
    ("Desde set/2026", "Bolsista de Iniciação Científica e Tecnológica (PIBICT)", "Fatec São Sebastião · Centro Paula Souza",
     "Pesquiso uma plataforma resiliente, integrada ao e-SUS PEC do Ministério da Saúde, para reduzir as faltas em consultas da "
     "Atenção Primária de São Sebastião. Orientação do prof. Douglas Fabiano Lourenço, em coautoria com a prof.ª Carla Fabiane "
     "Calixto da Silva Soares.", [
         "Desenvolvimento em Python da integração com a API do WhatsApp Business Platform (Meta), com lembretes interativos para o paciente confirmar ou desmarcar a consulta.",
         "Privacidade e LGPD desde a concepção: dados de saúde tratados como sensíveis, controle de acesso por perfil (RBAC), trilha de auditoria e relatórios só com dados agregados.",
         "Resiliência: contingência automática entre WhatsApp, SMS e e-mail, e experimento de injeção de falhas (engenharia do caos) com meta de recuperação em menos de 60 segundos, sem perda de registros.",
         "Arquitetura orientada a serviços, consumo de APIs RESTful e tratamento de exceções em tempo real.",
         "Resumo publicado e apresentado no SICLN 2026, no IFSP Caraguatatuba.",
     ]),
    ("Desde ago/2026", "Monitor de Extensão: Projeto de Inclusão Digital", "Fatec São Sebastião · Centro Paula Souza",
     "Levo informática básica e ferramentas digitais para quem está começando, em uma turma de cerca de 10 alunos da comunidade.", [
         "Monitoria presencial nas aulas de informática básica e ferramentas digitais.",
         "Apoio ao planejamento pedagógico e à gestão do curso.",
         "Divulgação e marketing das turmas.",
     ]),
    ("Desde set/2024", "Consultor de TI (Infraestrutura e Web)", "GBM Marketing Digital · autônomo",
     "Atendo pequenas empresas e profissionais liberais de São Sebastião e Ubatuba: cerca de 40 clientes desde 2024, "
     "do computador que não liga ao site no ar com HTTPS.", [
         "Suporte e infraestrutura: manutenção de computadores, instalação e configuração de softwares, suporte a usuários e resolução de problemas de rede.",
         "Domínios e publicação: configuração de domínio, DNS e e-mails, e deploy dos sites com HTTPS (certificado SSL).",
         "Desenvolvimento web: sites institucionais, landing pages e portfólios em PHP, JavaScript, HTML5, CSS3, Bootstrap, React e Framer.",
         "Dados: dashboards de indicadores para as rotinas contábeis e administrativas da Taiga Contabilidade.",
     ]),
    ("Jun/2024 a dez/2025", "Estagiário Técnico em Informática", "FUNDART · Fundação de Arte e Cultura de Ubatuba",
     "Fui o único responsável técnico local pela infraestrutura de TI da fundação, reportando à diretoria administrativa. "
     "Foi a minha escola de TI na prática: do chamado de suporte à rede, e do código ao processo de contratação pública.", [
         "Continuidade: suporte N1/N2, presencial e remoto, a 40 a 50 funcionários, e acionamento da operadora nas quedas de internet.",
         "Infraestrutura e rede: manutenção preventiva e corretiva de 37 a 40 computadores, notebooks, impressoras, câmeras, switches e roteadores, com montagem e crimpagem de cabeamento estruturado RJ45.",
         "Acessos: gestão das senhas dos usuários e configuração dos e-mails institucionais.",
         "Recuperação de dados e de sistemas com falha crítica usando Hiren's Boot e Ventoy.",
         "Gestão de ativos: inventário de hardware e software e manuais de uso para os funcionários.",
         "Avaliação de fornecedor: ETP e Termo de Referência (ago a out/2024) e equipe de apoio na Prova de Conceito (dez/2024) para contratar um software SaaS em nuvem para a Biblioteca Pública Municipal.",
         "Automação: sistema de empréstimos da Biblioteca em Google Sheets, com prazos e multas calculados por fórmulas (jan a fev/2025), como solução transitória até a implantação do SaaS.",
         "Especificações técnicas de computadores, dispositivos móveis e periféricos para pregões eletrônicos.",
     ]),
    ("2022 a 2025", "Bolsista de Iniciação Científica Júnior (PIC/OBMEP)", "IMPA · CNPq",
     "Quatro edições seguidas de estudo aprofundado, a partir do desempenho na olimpíada de matemática, com bolsa de Iniciação Científica Júnior do CNPq.", [
         "Participação consecutiva nas edições 16, 17, 18 e 19 do programa, de 2022 a 2025.",
         "Matemática avançada, raciocínio lógico, análise combinatória, teoria dos números, geometria e resolução de problemas.",
     ]),
]

# Barras da linha do tempo: (rótulo, início, fim, faixa). Fim None = até hoje;
# o fim é exclusivo (2026 significa até o fim de 2025). Use mes() para começar
# ou terminar no meio do ano.
LINHA_DO_TEMPO = [
    ("Ubatubasat: eletrônica e programação", 2019, 2025, "formacao"),
    ("PIC-OBMEP · IMPA", 2022, 2026, "pesquisa"),
    ("Ensino Médio Integrado ao Técnico", 2023, 2026, "formacao"),
    ("Estágio de TI · FUNDART", mes(2024, 6), 2026, "trabalho"),
    ("Consultor de TI · GBM Marketing Digital", mes(2024, 9), None, "trabalho"),
    ("ADS · Fatec São Sebastião", mes(2026, 2), None, "formacao"),
    ("Extensão: Inclusão Digital", mes(2026, 8), None, "trabalho"),
    ("Pesquisa PIBICT · e-SUS PEC + API Meta", mes(2026, 9), None, "pesquisa"),
]

# (título, resumo, [(pergunta, resposta)])
PESQUISA = [
    ("🏥 Modernização da Gestão de Fluxos e Agendamentos na Atenção Primária à Saúde de São Sebastião",
     "Integração segura ao e-SUS PEC via API Meta e mecanismos de contingência automatizados.", [
         ("Por que existe", "Muita gente falta à consulta na Atenção Primária, e cada falta é uma vaga que outra pessoa poderia ter usado. "
                            "A pesquisa quer reduzir esse absenteísmo em São Sebastião com lembretes que chegam a quem precisa."),
         ("O que é", "Uma plataforma resiliente que conecta o e-SUS PEC, o Prontuário Eletrônico do Cidadão do Ministério da Saúde, "
                     "à API do WhatsApp Business Platform, da Meta."),
         ("Como funciona", "A integração, escrita em Python sobre APIs RESTful e uma arquitetura orientada a serviços, envia lembretes interativos: "
                           "o paciente confirma ou desmarca a consulta na própria conversa, e a vaga pode voltar para a agenda."),
         ("Quando algo falha", "Mensagens de saúde não podem se perder em silêncio. Se o WhatsApp cair, a mensagem segue por SMS e, depois, por e-mail. "
                               "Para provar isso, o projeto injeta falhas de propósito (engenharia do caos) e mede quanto tempo o serviço leva para se recuperar, "
                               "com a meta de menos de 60 segundos e nenhum registro perdido."),
         ("Onde entra a segurança", "Dados de saúde são dados sensíveis pela LGPD, e o desenho da plataforma parte disso: controle de acesso por perfil (RBAC), "
                                    "trilha de auditoria e relatórios apenas com dados agregados."),
         ("Quem faz", "Sou o bolsista PIBICT do projeto, com orientação do prof. Douglas Fabiano Lourenço e coautoria da prof.ª Carla Fabiane Calixto da Silva Soares, "
                      "na Fatec São Sebastião."),
     ]),
    ("📐 Programa de Iniciação Científica Júnior: PIC/OBMEP",
     "Programa do IMPA, com apoio do CNPq, para quem se destaca na OBMEP.", [
         ("O que é", "Um programa de desenvolvimento de aptidões em matemática avançada, do qual participei com bolsa do CNPq."),
         ("O que estudei", "Raciocínio lógico, análise combinatória, teoria dos números, geometria e resolução de problemas."),
     ]),
]

CITACAO = ("MACHADO, G. B.; LOURENCO, D. F. Modernização da Gestão de Fluxos e Agendamentos na Atenção "
           "Primária à Saúde de São Sebastião: Integração Segura ao e-SUS PEC via API Meta e Mecanismos de "
           "Contingência Automatizados. In: Seminário de Inovação, Ciência e Tecnologia do Litoral Norte, "
           "2026, Caraguatatuba. Anais [...]. Caraguatatuba: IFSP Campus Caraguatatuba, 2026.")

# (ano, título, explicação)
PRODUCAO_TECNICA = [
    ("2026", "Rosto a Rosto", "Jogo apresentado na Game Jam, registrado como consultoria de aplicações web."),
    ("2025", "Soluções digitais para PMEs", "Consultoria com infraestrutura web, dashboards financeiros e contábeis e outras soluções para pequenas e médias empresas."),
    ("2025", "Gestão de Empréstimos da Biblioteca Municipal", "Sistema automatizado, de uso interno da FUNDART, para controlar os empréstimos da biblioteca."),
    ("2024", "ETP, TR e PoC para software de biblioteca", "Assessoramento técnico, com M. F. Aranha, na elaboração do Estudo Técnico Preliminar e do Termo de Referência e na avaliação da Prova de Conceito."),
]

# (período, curso, instituição)
FORMACAO = [
    ("2026 a 2028", "Análise e Desenvolvimento de Sistemas (graduação tecnológica, em andamento)", "Fatec São Sebastião · Centro Paula Souza"),
    ("2023 a 2025", "Ensino Médio Integrado ao Técnico em Informática", "EM Pres. Tancredo de Almeida Neves"),
]

# Grupo -> (explicação, [(ano, curso, instituição, horas ou None)]). Só entram
# os cursos ligados à área; o restante continua apenas no Lattes.
CURSOS = {
    "🛡️ Cibersegurança": (
        "A base do meu foco em Segurança da Informação: fundamentos, ataques cibernéticos e conscientização, com a Cisco, a USP e o CEETEPS.", [
        ("2026", "Introduction to Information Security (Edital ARI 004/2026)", "CEETEPS", 40),
        ("2026", "Cibersegurança: Segurança da Informação e Ataques Cibernéticos", "USP", 8),
        ("2026", "Introduction to Cybersecurity", "Cisco Networking Academy", None),
        ("2026", "Sensibilização para a Segurança Digital", "Cisco Networking Academy", None),
    ]),
    "💻 Programação": (
        "C para entender o que acontece perto da máquina, game jam para entregar com prazo curto e mentoria técnica para crescer na profissão.", [
        ("2026", "Introduction to the C Programming Language (Edital ARI 027/2026)", "CEETEPS", 40),
        ("2026", "Conexão Game Jam 2026", "CEETEPS", 8),
        ("2025 a 2026", "Tech Mentoring: Mentoria Técnica Profissional", "Vinicius Senger", None),
    ]),
    "🛰️ Ubatubasat: eletrônica e programação": (
        "Seis módulos, um por ano, que me levaram da eletrônica básica à programação.", [
        ("2024", "Módulo 6: Eletrônica e Programação", "EM Pres. Tancredo de Almeida Neves", 90),
        ("2023", "Módulo 5: Eletrônica e Programação", "EM Pres. Tancredo de Almeida Neves", 90),
        ("2022", "Módulo 4: Eletrônica e Programação", "EM Pres. Tancredo de Almeida Neves", 90),
        ("2021", "Módulo 3: Eletrônica e Programação", "EM Pres. Tancredo de Almeida Neves", 90),
        ("2020", "Módulo 2: Eletrônica Básica", "EM Pres. Tancredo de Almeida Neves", 90),
        ("2019", "Módulo 1: Eletrônica Básica", "EM Pres. Tancredo de Almeida Neves", 90),
    ]),
}

# (idioma, nível, na prática, comprovação)
IDIOMAS = [
    ("Português", "Nativo", "Compreende, fala, lê e escreve bem", "Língua materna"),
    ("Inglês", "Intermediário (B1)", "Lê e compreende bem; fala e escreve razoavelmente", "Certificado pelo CCAA · 152h · 2024 a 2025"),
    ("Inglês aeronáutico", "Aviation English Level 3", "Comunicação em inglês na aviação, na escala da OACI", "STP TRAINAIR PLUS OACI · ANAC · 2026"),
]

# (ano, título, detalhe, nível) — nível define a medalha: ouro, prata, bronze ou marca
PREMIOS = [
    ("2026", "1º lugar na 1ª Litoral Game Jam", "6ª Expo Game Jam · Fatec, polo São Sebastião", "ouro"),
    ("2026", "Aprovação na avaliação teórica de Piloto de Drone (RPAS)", "ANAC", "marca"),
    ("2026", "Proficiência em Aviation English Level 3", "STP TRAINAIR PLUS OACI · ANAC", "marca"),
    ("2026", "Resumo publicado e apresentado no SICLN 2026", "IFSP Caraguatatuba · e-SUS PEC + API Meta", "marca"),
    ("2026", "Avaliação técnica e arbitragem na OBR", "Olimpíada Brasileira de Robótica · etapa regional", "marca"),
    ("2025", "Menção Honrosa na 20ª OBMEP", "IMPA", "prata"),
    ("2024", "Menção Honrosa na 19ª OBMEP", "IMPA", "prata"),
    ("2023", "Menção Honrosa na 18ª OBMEP", "IMPA", "prata"),
    ("2023", "Menção Honrosa na 3ª Olimpíada Mandacaru de Matemática", "Comitê Organizador", "prata"),
    ("2021", "Medalha de Bronze na 16ª OBMEP", "IMPA", "bronze"),
]

# (ano, evento, tipo)
EVENTOS = [
    ("2026", "1ª Conexão Game Jam · 1ª Litoral Game Jam · 6ª Expo Game Jam, com os jogos Paradoxo de Wilson e Rosto a Rosto", "Feira"),
    ("2026", "Seminário de Inovação, Ciência e Tecnologia do Litoral Norte (SICLN 2026)", "Simpósio"),
    ("2026", "5º Encontro do Clube da Robótica", "Seminário"),
    ("2025", "The Developer's Conference (TDC 2025)", "Congresso"),
    ("2025", "OBMEP 2025", "Olimpíada"),
    ("2024", "OBMEP 2024", "Olimpíada"),
    ("2024", "Olimpíada Brasileira de Astronomia e Astronáutica (OBA 2024)", "Olimpíada"),
    ("2023", "OBMEP 2023", "Olimpíada"),
    ("2023", "Olimpíada Mandacaru de Matemática (3ª edição)", "Olimpíada"),
    ("2022", "OBMEP 2022", "Olimpíada"),
    ("2022", "Olimpíada Brasileira de Astronomia e Astronáutica (OBA 2022)", "Olimpíada"),
    ("2021", "OBMEP 2021", "Olimpíada"),
]

# Destaques: (título, repositório, resumo, stack, site ou None)
DESTAQUES = [
    ("Verto", "Verto-Multi-purpose-Media-Security-Processing-Suite",
     "Suíte local-first com 40 ferramentas de IA, criptografia, binários e mídia. Os dados sensíveis ficam na máquina do usuário.",
     ["Python", "Flask", "Demucs", "rembg", "faster-whisper", "AES-256", "yt-dlp"], None),
    ("Massive OSINT Framework", "Massive-OSINT-Communication-Framework",
     "Coleta de dados públicos (OSINT) em múltiplas fontes e automação de comunicação via WhatsApp Web.",
     ["Python", "Selenium", "BeautifulSoup4", "Pandas", "Pillow"], None),
    ("Ressonance", "tcc",
     "Meu TCC: plataforma de música com um algoritmo diferente, com artistas, álbuns, playlists, podcasts, recomendações e login social.",
     ["PHP", "JavaScript", "CSS", "OAuth"], "https://ressonance.hyperphp.com/"),
    ("Regulador Financeiro", "reguladorfinanceiro",
     "Monitoramento de mercado com atraso de 15 min: ações e FIIs, carteira, recomendações, análise técnica e dividendos.",
     ["Python", "Flask", "SQLite", "yfinance", "pandas", "APScheduler"], None),
    ("Calcula Passagem", "CalcularPassagens",
     "Soma as viagens de ônibus entre Ubatuba, Caraguatatuba e São Sebastião e mostra quanto colocar no cartão.",
     ["HTML", "JavaScript", "Netlify"], "https://calcularpassagens.netlify.app/"),
    ("Mundo Ágape", "MundoAgape",
     "Site do ministério infantil da Igreja Ágape, com lições, fotos, eventos e recursos em um só lugar.",
     ["HTML", "CSS", "JavaScript"], "https://mundoagape.netlify.app/"),
]

# Portfólio (gbm-mkt.netlify.app)
SERVICOS = ["Suporte e Infraestrutura de TI", "Domínio, DNS e E-mail", "Deploy com HTTPS",
            "Desenvolvimento Web", "Dashboards de Indicadores", "Design Visual", "Programação",
            "Gerenciamento de Conteúdo", "Prototipagem Digital", "Design UI/UX", "Design Gráfico",
            "Edição de Imagens"]
PROJETOS_ENTREGUES = 30
CLIENTES_ATENDIDOS = 40  # "cerca de 40", desde set/2024
# Clientes da consultoria citados no LinkedIn: (nome, o que fiz)
CLIENTES = [
    ("Taiga Contabilidade", "Dashboards de indicadores para as rotinas contábeis e administrativas, e suporte técnico"),
    ("Noori Contabilidade", "Consultoria de TI"),
    ("Loc Andaimes", "Site institucional, gerenciamento do Instagram e suporte técnico"),
    ("Relicário P2", "Site institucional"),
    ("Luiz Cesar Corretor de Imóveis", "Site imobiliário com catálogo, busca e painel de gestão, em PHP e MySQL"),
    ("Portfel", "Suporte técnico aos consultores financeiros"),
]
# (perfil, nome, trabalho)
PERFIS = [
    ("gbm_mkt", "GBM Marketing Digital", "Perfil oficial, com cases e novidades"),
    ("loc_andaimes_", "Loc Andaimes", "Gerenciamento completo do Instagram"),
    ("junior.bgouvea", "Reginaldo Bueno de Gouvêa Junior", "Posts, iLinks e website"),
    ("felipej.consultor", "Felipe João", "Posts e iLinks"),
    ("twbteacherwillians", "Teacher Willians Batistela", "Posts de divulgação de cursos e aulas"),
    ("oliveira_bicicletaria", "Bicicletaria Oliveira", "Posts desenvolvidos pela GBM"),
]


def total_cursos() -> int:
    return sum(len(lista) for _, lista in CURSOS.values())


def total_horas() -> int:
    return sum(horas or 0 for _, lista in CURSOS.values() for *_, horas in lista)
