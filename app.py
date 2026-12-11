import streamlit as st

st.set_page_config(page_title="Portfólio - Fernanda Vergo", page_icon="💻")

st.title("💻 Portfólio Tech - Fernanda Vergo")
st.subheader("Bem-vindo(a) à minha página pessoal!")

st.header("Sobre mim")

st.image(
    "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?w=800",
    caption="Desenvolvimento e Tecnologia",
    use_container_width=True
)

st.write("""
Olá! Meu nome é Fernanda e sou estudante do curso Técnico em Informática.
Desde que comecei a estudar tecnologia, descobri uma grande paixão por entender como os sistemas funcionam por trás das telas.
Gosto muito de resolver problemas através da lógica de programação e criar soluções práticas para o dia a dia.
Atualmente, estou focada em aprimorar meus conhecimentos em desenvolvimento web, Python e bancos de dados.
Meu objetivo é continuar evoluindo na área de TI, participar de projetos desafiadores e construir uma carreira sólida como desenvolvedora.
""")

st.divider()

st.header("Minha formação")

st.write("**Curso:** Técnico em Informática")
st.write("**Instituição de ensino:** Instituto Federal (IFMS) / Escola Técnica")
st.write("**Período atual:** 2º Semestre")

st.write("**Disciplinas favoritas:**")
st.markdown("""
* Lógica de Programação e Algoritmos
* Desenvolvimento Web e Frameworks
* Banco de Dados
""")

st.divider()

st.header("Minhas habilidades")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Conhecimentos Técnicos")
    st.markdown("""
    * Programação em Python e Java
    * Criação de páginas com HTML, CSS e Streamlit
    * Versionamento de código com Git e GitHub
    """)

with col2:
    st.subheader("Hobbies e Atividades")
    st.markdown("""
    * Explorar novas ferramentas de tecnologia
    * Ouvir música enquanto programo
    * Jogos digitais e resolução de quebra-cabeças
    """)

st.subheader("Área de atuação desejada")
st.write("""
Gostaria de trabalhar na área de **Desenvolvimento de Software (Full Stack)**, pois tenho interesse tanto na criação de interfaces intuitivas para os usuários quanto na construção da lógica e estrutura de dados no servidor.
""")

st.divider()

st.header("Conheça o visitante")
st.write("Preencha os dados abaixo para interagirmos:")

nome_visitante = st.text_input("Digite seu nome:")
idade_visitante = st.number_input("Informe sua idade:", min_value=0, max_value=120, step=1)
curso_interesse = st.selectbox(
    "Qual curso ou área mais te interessa?",
    ["Técnico em Informática", "Análise e Desenvolvimento de Sistemas", "Engenharia de Software", "Redes de Computadores"]
)
mensagem_visitante = st.text_area("Deixe uma mensagem ou comentário:")

if st.button("Exibir informações"):
    if nome_visitante.strip() == "":
        st.warning("Por favor, digite o seu nome antes de exibir as informações.")
    else:
        st.success("Dados registrados com sucesso!")
        st.write(f"**Nome:** {nome_visitante}")
        st.write(f"**Idade:** {idade_visitante} anos")
        st.write(f"**Curso de interesse:** {curso_interesse}")
        st.write(f"**Mensagem:** {mensagem_visitante}")
        
        if idade_visitante >= 18:
            st.info("Status: Você é **maior de idade**.")
        else:
            st.info("Status: Você é **menor de idade**.")

st.divider()

st.header("Calculadora")
st.write("Insira dois valores e escolha a operação desejada para calcular:")

numero1 = st.number_input("Primeiro valor:", value=0.0, format="%.2f")
numero2 = st.number_input("Segundo valor:", value=0.0, format="%.2f")
operacao = st.selectbox(
    "Escolha a operação:",
    ["Adição (+)", "Subtração (-)", "Multiplicação (*)", "Divisão (/)"]
)

if st.button("Calcular"):
    if operacao == "Adição (+)":
        resultado = numero1 + numero2
        st.success(f"O valor final da soma é: **{resultado:.2f}**")
        
    elif operacao == "Subtração (-)":
        resultado = numero1 - numero2
        st.success(f"O valor final da subtração é: **{resultado:.2f}**")
        
    elif operacao == "Multiplicação (*)":
        resultado = numero1 * numero2
        st.success(f"O valor final da multiplicação é: **{resultado:.2f}**")
        
    elif operacao == "Divisão (/)":
        if numero2 == 0:
            st.error("Operação inválida: o divisor não pode ser igual a zero.")
        else:
            resultado = numero1 / numero2
            st.success(f"O valor final da divisão é: **{resultado:.2f}**")
