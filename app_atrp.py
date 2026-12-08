import os
from datetime import datetime
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Diagnóstico Digital - ATRP Propriá/SE",
    page_icon="🌱",
    layout="centered",
)

# Garante que o CSV seja sempre salvo dentro da pasta do aplicativo (app_atrp/)
DIRETORIO_BASE = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CSV = os.path.join(DIRETORIO_BASE, "dados_entrevistas_atrp_v2.csv")

# Estados iniciais em branco (None / vazio) para evitar viés de resposta padrão
ESTADOS_PADRAO = {
    "p1_nome": "",
    "p2_faixa_etaria": None,
    "p3_escolaridade": None,
    "p4_atividade": None,
    "p4_outra": "",
    "p5_dispositivos": [],
    "p5_outros": "",
    "p6_internet": None,
    "p6_outros": "",
    "p7_qualidade": None,
    "p8_ferramentas": [],
    "p8_outros": "",
    "p9_comercializacao": None,
    "p10_dificuldade": None,
    "p11_seguranca": None,
    "p12_boas_praticas": None,
    "p13_curso_interesse": [],
    "p14_formato": None,
    "fb_facilidade": None,
    "fb_comentario": "",
}

if st.session_state.get("limpar_formulario", False):
    for chave, valor_padrao in ESTADOS_PADRAO.items():
        st.session_state[chave] = list(valor_padrao) if isinstance(valor_padrao, list) else valor_padrao
    st.session_state["limpar_formulario"] = False

for chave, valor_padrao in ESTADOS_PADRAO.items():
    if chave not in st.session_state:
        st.session_state[chave] = list(valor_padrao) if isinstance(valor_padrao, list) else valor_padrao

st.title("🌱 Inclusão Digital — ATRP (Propriá/SE)")
st.caption(
    "Atividade Extensionista II (UNINTER) • Coleta de Dados em Campo e Diagnóstico Sociotecnológico"
)

if "mensagem_sucesso" in st.session_state:
    st.success(st.session_state.pop("mensagem_sucesso"))

aba_coleta, aba_painel = st.tabs(
    ["📋 Nova Entrevista (14 Indicadores)", "📊 Painel de Dados & Relatório"]
)

with aba_coleta:
    st.subheader("1. Perfil Socioeconômico e Produtivo")

    p1_nome = st.text_input(
        "01. Nome ou Iniciais do(a) Associado(a):",
        placeholder="Ex.: Maria S. ou José A.",
        key="p1_nome",
    )
    p2_faixa_etaria = st.selectbox(
        "02. Faixa etária:",
        [
            "12 a 17 anos",
            "18 a 29 anos",
            "30 a 44 anos",
            "45 a 59 anos",
            "60 anos ou mais",
        ],
        index=None,
        placeholder="Selecione a faixa etária...",
        key="p2_faixa_etaria",
    )
    p3_escolaridade = st.selectbox(
        "03. Grau de escolaridade:",
        [
            "Não alfabetizado / Apenas assina o nome",
            "Fundamental incompleto",
            "Fundamental completo",
            "Médio incompleto / completo",
            "Superior incompleto / completo",
        ],
        index=None,
        placeholder="Selecione a escolaridade...",
        key="p3_escolaridade",
    )

    col_atv1, col_atv2 = st.columns([1.3, 1])
    with col_atv1:
        p4_atividade = st.selectbox(
            "04. Principal atividade desenvolvida:",
            [
                "Rizicultura (cultivo de arroz)",
                "Agricultura familiar / Hortaliças / Fruticultura",
                "Pecuária / Criação de animais",
                "Pesca artesanal / Aquicultura",
                "Outra atividade",
            ],
            index=None,
            placeholder="Selecione a atividade...",
            key="p4_atividade",
        )
    with col_atv2:
        if p4_atividade == "Outra atividade":
            p4_outra_especificar = st.text_input(
                "Qual?",
                placeholder="Ex.: Comércio local, artesanato",
                key="p4_outra",
            )
        else:
            p4_outra_especificar = ""

    st.subheader("2. Acesso Tecnológico e Conectividade")

    col_eq1, col_eq2 = st.columns([1.3, 1])
    with col_eq1:
        p5_dispositivos = st.multiselect(
            "05. Quais equipamentos possui ou utiliza no dia a dia?",
            [
                "Smartphone (celular com internet)",
                "Celular simples (apenas ligações/SMS)",
                "Computador ou Notebook",
                "Tablet",
                "Nenhum equipamento próprio",
                "Outros",
            ],
            placeholder="Selecione uma ou mais opções...",
            key="p5_dispositivos",
        )
    with col_eq2:
        if "Outros" in p5_dispositivos:
            p5_outros_especificar = st.text_input(
                "Qual(is)?",
                placeholder="Ex.: Smart TV, maquininha",
                key="p5_outros",
            )
        else:
            p5_outros_especificar = ""

    col_net1, col_net2 = st.columns([1.3, 1])
    with col_net1:
        p6_internet = st.selectbox(
            "06. Como acessa a internet com maior frequência?",
            [
                "Dados móveis (4G/5G no celular)",
                "Wi-Fi residencial ou na sede da Associação",
                "Ambos (Wi-Fi e dados móveis)",
                "Não possui acesso à internet",
                "Outros",
            ],
            index=None,
            placeholder="Selecione o meio de acesso...",
            key="p6_internet",
        )
    with col_net2:
        if p6_internet == "Outros":
            p6_outros_especificar = st.text_input(
                "Qual?",
                placeholder="Ex.: Starlink, internet via rádio",
                key="p6_outros",
            )
        else:
            p6_outros_especificar = ""

    st.markdown("**07. Como avalia a qualidade da conexão na sua propriedade/região?**")
    p7_qualidade = st.radio(
        "07. Qualidade da conexão:",
        ["Sem sinal", "Muito instável", "Razoável", "Boa / Estável"],
        index=None,
        horizontal=True,
        label_visibility="collapsed",
        key="p7_qualidade",
    )

    cores_sinal = {
        "Sem sinal": ("#e63946", 25),
        "Muito instável": ("#f77f00", 50),
        "Razoável": ("#8ac926", 75),
        "Boa / Estável": ("#2dc653", 100),
    }
    if p7_qualidade in cores_sinal:
        cor_atual, largura_atual = cores_sinal[p7_qualidade]
    else:
        cor_atual, largura_atual = ("#555555", 0)

    st.markdown(
        f"""
        <div style="background-color:#2b2b2b; border-radius:8px; height:12px; width:100%; margin-top:-8px; margin-bottom:16px;">
            <div style="background-color:{cor_atual}; width:{largura_atual}%; height:12px; border-radius:8px; transition: all 0.3s ease;"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("3. Comportamento Digital e Uso Profissional")

    col_app1, col_app2 = st.columns([1.3, 1])
    with col_app1:
        p8_ferramentas = st.multiselect(
            "08. Quais aplicativos ou serviços digitais já utiliza?",
            [
                "WhatsApp",
                "Redes Sociais (Instagram / Facebook / YouTube)",
                "Aplicativos bancários / PIX",
                "Gov.br / Meu INSS / CAF (Cadastro Nacional da Agricultura Familiar)",
                "Planilhas ou controle financeiro digital",
                "Uso com ajuda de familiares ou da Associação",
                "Nenhum",
                "Outros",
            ],
            placeholder="Selecione uma ou mais opções...",
            key="p8_ferramentas",
        )
    with col_app2:
        if "Outros" in p8_ferramentas:
            p8_outros_especificar = st.text_input(
                "Qual(is)?",
                placeholder="Ex.: E-mail, portal bancário",
                key="p8_outros",
            )
        else:
            p8_outros_especificar = ""

    p9_comercializacao = st.radio(
        "09. Utiliza redes sociais ou WhatsApp para divulgar ou vender sua produção?",
        [
            "Sim, com frequência",
            "Às vezes, de forma informal",
            "Não utilizo, mas tenho interesse em aprender",
            "Não utilizo e não tenho interesse",
        ],
        index=None,
        key="p9_comercializacao",
    )
    p10_dificuldade = st.selectbox(
        "10. Qual a principal barreira para usar mais a tecnologia no dia a dia?",
        [
            "Falta de orientação prática (não tive quem ensinasse)",
            "Receio de mexer e errar, apagar algo ou perder dinheiro",
            "Dificuldade de leitura ou telas complexas",
            "Custo de internet ou aparelho adequado",
            "Falta de sinal na zona rural",
            "Não sinto dificuldade",
        ],
        index=None,
        placeholder="Selecione a principal barreira...",
        key="p10_dificuldade",
    )

    st.subheader("4. Segurança Digital e Demandas de Capacitação")

    p11_seguranca = st.radio(
        "11. Você ou alguém da sua família já recebeu mensagens falsas de banco, PIX ou benefício?",
        [
            "Sim, já sofremos tentativa de golpe ou perda de acesso a conta",
            "Recebemos mensagens suspeitas, mas ficamos na dúvida do que fazer",
            "Não, sabemos identificar e nos proteger",
            "Não utilizo serviços digitais ou bancários",
        ],
        index=None,
        key="p11_seguranca",
    )
    p12_boas_praticas = st.selectbox(
        "12. Como costuma guardar suas senhas e dados importantes?",
        [
            "Anotados em papel / caderno",
            "Memorizados ou iguais para tudo",
            "Não utilizo senhas / peço ajuda a familiares",
            "Uso recursos de segurança do celular (digital/gerenciador)",
        ],
        index=None,
        placeholder="Selecione como guarda as senhas...",
        key="p12_boas_praticas",
    )
    p13_curso_interesse = st.multiselect(
        "13. Quais temas de capacitação prática seriam mais úteis para você na ATRP?",
        [
            "Uso seguro do WhatsApp, PIX e prevenção contra golpes digitais",
            "Acesso a serviços públicos rurais (Gov.br, Meu INSS, CAF, crédito rural)",
            "Divulgação e vendas da produção rural pelas redes sociais",
            "Controle simples de custos e produção no celular",
            "Informática básica (uso de celular e computador do zero)",
        ],
        placeholder="Selecione os temas de interesse...",
        key="p13_curso_interesse",
    )
    p14_formato = st.radio(
        "14. Qual o melhor formato e momento para participar das oficinas na Associação?",
        [
            "Oficinas presenciais práticas na sede da ATRP (em dias de reunião)",
            "Encontros presenciais em grupo no contraturno com apostila impressa",
            "Vídeos curtos explicativos enviados no grupo de WhatsApp da ATRP",
        ],
        index=None,
        key="p14_formato",
    )

    st.divider()
    st.subheader("5. Validação e Feedback do Aplicativo")

    fb_facilidade = st.radio(
        "Feedback 1 — A tela e as perguntas deste aplicativo foram fáceis de entender?",
        ["Sim, muito claro e fácil", "Razoável, precisei de ajuda", "Difícil"],
        index=None,
        horizontal=True,
        key="fb_facilidade",
    )
    fb_comentario = st.text_input(
        "Feedback 2 — Comentário ou sugestão sobre a ferramenta:",
        placeholder="Ex.: Gostei de responder pelo celular...",
        key="fb_comentario",
    )

    if st.button("💾 Salvar Entrevista no Banco de Dados", use_container_width=True, type="primary"):
        campos_obrigatorios = [
            (p1_nome.strip(), "01. Nome ou Iniciais"),
            (p2_faixa_etaria, "02. Faixa etária"),
            (p3_escolaridade, "03. Grau de escolaridade"),
            (p4_atividade, "04. Principal atividade"),
            (p5_dispositivos, "05. Equipamentos utilizados"),
            (p6_internet, "06. Acesso à internet"),
            (p7_qualidade, "07. Qualidade da conexão"),
            (p8_ferramentas, "08. Aplicativos utilizados"),
            (p9_comercializacao, "09. Uso para divulgação/vendas"),
            (p10_dificuldade, "10. Principal barreira"),
            (p11_seguranca, "11. Segurança e golpes"),
            (p12_boas_praticas, "12. Gestão de senhas"),
            (p13_curso_interesse, "13. Temas de capacitação"),
            (p14_formato, "14. Formato das oficinas"),
            (fb_facilidade, "Feedback 1 (Facilidade de uso)"),
        ]
        faltantes = [nome for valor, nome in campos_obrigatorios if not valor]

        if faltantes:
            st.error(f"Responda todos os itens antes de salvar. Pendente(s): {', '.join(faltantes)}.")
        elif p4_atividade == "Outra atividade" and not p4_outra_especificar.strip():
            st.error("Digite qual é a outra atividade no campo 'Qual?' do item 04.")
        elif "Outros" in p5_dispositivos and not p5_outros_especificar.strip():
            st.error("Digite qual(is) equipamento(s) no campo 'Qual(is)?' do item 05.")
        elif p6_internet == "Outros" and not p6_outros_especificar.strip():
            st.error("Digite qual tipo de acesso no campo 'Qual?' do item 06.")
        elif "Outros" in p8_ferramentas and not p8_outros_especificar.strip():
            st.error("Digite qual(is) aplicativo(s) no campo 'Qual(is)?' do item 08.")
        else:
            agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            nome_salvo = p1_nome.strip()

            atividade_final = (
                f"Outra atividade: {p4_outra_especificar.strip()}"
                if p4_atividade == "Outra atividade"
                else p4_atividade
            )

            lista_disp = [
                f"Outros ({p5_outros_especificar.strip()})" if item == "Outros" else item
                for item in p5_dispositivos
            ]
            dispositivos_final = "; ".join(lista_disp)

            internet_final = (
                f"Outros ({p6_outros_especificar.strip()})"
                if p6_internet == "Outros"
                else p6_internet
            )

            lista_apps = [
                f"Outros ({p8_outros_especificar.strip()})" if item == "Outros" else item
                for item in p8_ferramentas
            ]
            ferramentas_final = "; ".join(lista_apps)

            novo_registro = {
                "data_hora": agora,
                "entrevistado": nome_salvo,
                "02_faixa_etaria": p2_faixa_etaria,
                "03_escolaridade": p3_escolaridade,
                "04_atividade": atividade_final,
                "05_dispositivos": dispositivos_final,
                "06_acesso_internet": internet_final,
                "07_qualidade_sinal": p7_qualidade,
                "08_apps_utilizados": ferramentas_final,
                "09_uso_comercial": p9_comercializacao,
                "10_principal_barreira": p10_dificuldade,
                "11_seguranca_golpes": p11_seguranca,
                "12_gestao_senhas": p12_boas_praticas,
                "13_temas_capacitacao": "; ".join(p13_curso_interesse),
                "14_formato_oficina": p14_formato,
                "feedback_usabilidade": fb_facilidade,
                "feedback_comentario": fb_comentario.strip() if fb_comentario.strip() else "Sem observações adicionais",
            }

            df_novo = pd.DataFrame([novo_registro])
            if os.path.exists(ARQUIVO_CSV):
                df_novo.to_csv(ARQUIVO_CSV, mode="a", header=False, index=False, encoding="utf-8-sig")
            else:
                df_novo.to_csv(ARQUIVO_CSV, mode="w", header=True, index=False, encoding="utf-8-sig")

            st.session_state["mensagem_sucesso"] = (
                f"✅ Entrevista de **{nome_salvo}** salva em {agora}! Formulário limpo para o próximo associado."
            )
            st.session_state["limpar_formulario"] = True
            st.rerun()

with aba_painel:
    st.subheader("Registro de Fluxo de Dados e Indicadores Coletados")
    if os.path.exists(ARQUIVO_CSV):
        df = pd.read_csv(ARQUIVO_CSV, encoding="utf-8-sig")

        if len(df) > 0:
            col_m1, col_m2 = st.columns(2)
            col_m1.metric("Total de Associados Entrevistados", len(df))
            col_m2.metric("Último Registro", df.iloc[-1]["entrevistado"])

            st.markdown("#### 📋 Histórico de Acessos e Feedbacks")
            st.dataframe(
                df[["data_hora", "entrevistado", "02_faixa_etaria", "04_atividade", "07_qualidade_sinal", "feedback_usabilidade"]],
                use_container_width=True,
            )

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### Principais Barreiras Tecnológicas")
                st.bar_chart(df["10_principal_barreira"].value_counts())
            with col2:
                st.markdown("#### Segurança Digital e Golpes")
                st.bar_chart(df["11_seguranca_golpes"].value_counts())

            col3, col4 = st.columns(2)
            with col3:
                st.markdown("#### Aplicativos Mais Utilizados")
                apps_individuais = df["08_apps_utilizados"].dropna().str.split("; ").explode()
                st.bar_chart(apps_individuais.value_counts())
            with col4:
                st.markdown("#### Temas de Capacitação Demandados")
                temas_individuais = df["13_temas_capacitacao"].dropna().str.split("; ").explode()
                st.bar_chart(temas_individuais.value_counts())

            st.divider()
            col_dl, col_undo = st.columns([2, 1])
            with col_dl:
                csv_bytes = df.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
                st.download_button(
                    label="⬇️ Baixar Planilha Completa (CSV)",
                    data=csv_bytes,
                    file_name="diagnostico_atrp_propria.csv",
                    mime="text/csv",
                    use_container_width=True,
                )
            with col_undo:
                if st.button("🗑️ Remover Último Registro", use_container_width=True):
                    df_reduzido = df.iloc[:-1]
                    if len(df_reduzido) > 0:
                        df_reduzido.to_csv(ARQUIVO_CSV, index=False, encoding="utf-8-sig")
                    else:
                        os.remove(ARQUIVO_CSV)
                    st.rerun()

            st.markdown("#### 🎯 Remover um Registro Específico")
            opcoes_remocao = [
                f"#{idx} — {row['entrevistado']} ({row['data_hora']})"
                for idx, row in df.iterrows()
            ]
            registro_escolhido = st.selectbox(
                "Selecione a entrevista que deseja excluir:",
                options=opcoes_remocao,
                index=None,
                placeholder="Escolha um registro pelo número, nome e horário...",
                key="registro_para_remover",
            )
            if registro_escolhido is not None:
                indice_alvo = int(registro_escolhido.split(" — ")[0].replace("#", ""))
                if st.button("❌ Confirmar Exclusão do Registro Selecionado", use_container_width=True):
                    df_sem_alvo = df.drop(index=indice_alvo).reset_index(drop=True)
                    if len(df_sem_alvo) > 0:
                        df_sem_alvo.to_csv(ARQUIVO_CSV, index=False, encoding="utf-8-sig")
                    else:
                        os.remove(ARQUIVO_CSV)
                    st.rerun()
        else:
            st.warning("O arquivo de dados está vazio. Preencha uma entrevista na primeira aba.")
    else:
        st.warning("Nenhuma entrevista registrada ainda. Preencha o formulário na primeira aba para iniciar.")