import streamlit as st

st.title("Historia y Trayectoria de Lionel Messi")
st.write("""
Lionel Messi nació el 24 de junio de 1987 en Rosario, Argentina.
- A los 13 años llegó al FC Barcelona.
- Debutó profesional en 2004.
- Fichó por PSG en 2021 y por Inter de Miami en 2023.
""")
st.image("images/messi_historia.jpg", caption="Messi en sus inicios", use_container_width=True)

opcion = st.selectbox("Elige una etapa:", ["Infancia", "Barcelona", "Selección Argentina"])
if opcion == "Infancia":
    st.write("Messi creció en Rosario, jugó en Newell’s Old Boys.")
elif opcion == "Barcelona":
    st.write("Debutó en 2004 y se convirtió en ídolo del club.")
else:
    st.write("Con Argentina ganó Copa América 2021 y Mundial 2022.")
