import streamlit as st

st.set_page_config(
    page_title="Dia dos namorados",
    page_icon="❤️",
    layout="centered"
)
st.title("🔒 Sistema Interno")
st.subheader("Avaliação Confidencial")

# =====================================
# ESTADO INICIAL
# =====================================

if "fase" not in st.session_state:
    st.session_state.fase = 0

if "acertou" not in st.session_state:
    st.session_state.acertou = False


# =====================================
# CAPA
# =====================================

if st.session_state.fase == 0:

    st.title("🏆 Desafio Dia dos Namorados - 12/06/2026")
    st.subheader("Diretora de Inovação")

    st.markdown("""
    Parabéns pela eleição, Diretora de Inovação!

    Antes de assumir oficialmente o cargo,
    você precisa concluir uma última avaliação.

    Tema:

    ## ❤️ Nossa História ❤️
    Boa sorte. ❤️
    """)

    if st.button("Iniciar Missão"):
        st.session_state.fase = 1
        st.rerun()


# =====================================
# MISSÃO 0
# =====================================

elif st.session_state.fase == 1:

    st.header("📊 Missão 0 — Análise Quantitativa")

    if not st.session_state.acertou:

        with st.form("form4"):

            resposta = st.text_input(
                "Resolva: 2x + 4 = 12"
            )

            enviado = st.form_submit_button("Validar")

            if enviado:

                if resposta.strip() == "4":
                    st.session_state.acertou = True
                    st.rerun()

                else:
                    st.error("❌ Revise seus cálculos.")

    else:

        st.success("✅ Correto!")

        st.info("""
        ➕ Dica: O resultado é o número de missões que deverão ser resolvidas! E cada missão tem uma recompensa...
        """)

        if st.button("Próxima missão"):

            st.session_state.fase = 2
            st.session_state.acertou = False
            st.rerun()
# =====================================
# MISSÃO 1
# =====================================

elif st.session_state.fase == 2:

    st.header("📍 Missão 1 — Origem do Projeto")

    if not st.session_state.acertou:

        with st.form("form1"):

            resposta = st.text_input(
                "Antes da visita à Avel, onde aconteceu nosso primeiro beijo?"
            )

            enviado = st.form_submit_button("Validar")

            if enviado:

                if resposta.lower().strip() == "parcão":
                    st.session_state.acertou = True
                    st.rerun()

                else:
                    st.error("❌ Tente novamente.")

    else:

        st.success("✅ Correto!")

        st.info("""
        🌸 Presente desbloqueado!

        Dica:

        Procure onde descansamos durante a noite.
        """)

        if st.button("Próxima Missão"):

            st.session_state.fase = 3
            st.session_state.acertou = False
            st.rerun()


# =====================================
# MISSÃO 2
# =====================================

elif st.session_state.fase == 3:

    st.header("🎉 Missão 2 — Comemorações")

    if not st.session_state.acertou:

        with st.form("form2"):

            resposta = st.text_input(
                "Onde fomos jantar no dia que começamos a namorar?"
            )

            enviado = st.form_submit_button("Validar")

            if enviado:

                if resposta.lower().strip() == "outback":
                    st.session_state.acertou = True
                    st.rerun()

                else:
                    st.error("❌ Resposta incorreta.")

    else:

        st.success("✅ Correto!")

        st.info("""
        🍫 Bônus por desempenho liberado.

        Procure sua recompensa em um lugar
        associado às coisas doces da casa.
        """)

        if st.button("Próxima Missão"):

            st.session_state.fase = 4
            st.session_state.acertou = False
            st.rerun()


# =====================================
# MISSÃO 3
# =====================================

elif st.session_state.fase == 4:

    st.header("🎤 Missão 3 — O Evento do ano")

    if not st.session_state.acertou:

        with st.form("form3"):

            resposta = st.text_input(
                "Qual foi o nome do evento que fizemos história em Lajeado?"
            )

            enviado = st.form_submit_button("Validar")

            if enviado:

                if resposta.lower().strip() == "empodera":
                    st.session_state.acertou = True
                    st.rerun()

                else:
                    st.error("❌ Tente novamente.")

    else:

        st.success("✅ Correto!")

        st.info("""
        📸 Algumas lembranças merecem ser guardadas.

        Procure onde eu "perdi" meu moletom.
        """)

        if st.button("Próxima Missão"):

            st.session_state.fase = 5
            st.session_state.acertou = False
            st.rerun()




# =====================================
# MISSÃO FINAL
# =====================================

elif st.session_state.fase == 5:

    st.header("✈️ Missão Final")

    if not st.session_state.acertou:

        with st.form("form5"):

            resposta = st.text_input(
                "O que tornou Gramado, Garopaba e Uruguai tão especiais?"
            )

            enviado = st.form_submit_button("Validar")

            if enviado:

                resposta = resposta.lower().strip()

                validas = [
                    "nós",
                    "nos",
                    "nós dois",
                    "nos dois",
                    "eu e você",
                    "você e eu",
                    "amor"
                ]

                if resposta in validas:
                    st.session_state.acertou = True
                    st.rerun()

                else:
                    st.error("❤️ Pense um pouco mais.")

    else:

        st.balloons()

        st.success("🏆 Certificação Concluída!")

        st.markdown("""
        ## Resultado Final

        ✅ Inteligente

        ✅ Linda

        ✅ Diretora de Inovação

        ✅ Amor da minha vida ❤️
        """)

        st.info("""
        🎁 Última dica:

        O prêmio final está no lugar em que se arruma para sair.
        """)
