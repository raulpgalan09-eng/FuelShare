import streamlit as st
st.title("FuelShare")
st.write("Calcula los gastos para una travesía en coche")
st.header("Parámetros")
distancia = st.number_input("Distancia (km)", min_value=0.0)
consumo = st.number_input("Consumo (L/km)", min_value=0.0)
combustible = st.number_input("Precio combustible (€/L)", min_value=0.0)
peaje = st.number_input("Peaje (€)", min_value=0.0)
aparcamiento = st.number_input("Aparcamiento (€)", min_value=0.0)
persoas = st.slider("Número de persoas", 2, 15, 4)


tipo_viaxe = st.radio(
    "Tipo de viaxe",
    ["Só ida", "Ida e volta"]
)
if tipo_viaxe == "Ida e volta":
    distancia_total = distancia * 2
else:
    distancia_total = distancia

litros = distancia_total * consumo

gasto_combustible = litros * combustible

total = gasto_combustible + peaje + aparcamiento

importe = total / persoas

st.divider()
st.header("Resultados")

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Custo total da viaxe",
        f"{total:.2f} €"
    )

with col2:
    st.metric(
        "Custo por persoa",
        f"{importe:.2f} €"
    )

st.write(f"**Distancia total:** {distancia_total:.2f} km")
st.write(f"**Combustible consumido:** {litros:.2f} litros")

st.divider()
st.header("📊 Distribución dos gastos")

gastos = {
    "Combustible": gasto_combustible,
    "Peaxes": peaxe,
    "Aparcadoiro": aparcamento
}

datos = pd.DataFrame(
    {
        "Concepto": list(gastos.keys()),
        "Importe (€)": list(gastos.values())
    }
)

st.bar_chart(
    datos,
    x="Concepto",
    y="Importe (€)",
    color="#2E86AB"
)
