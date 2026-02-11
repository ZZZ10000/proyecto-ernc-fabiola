import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="Proyecto ERNC - Fabiola Sandoval", page_icon="🌱", layout="wide")

st.title("🌱 Proyecto ERNC - Expansión Agrícola Sustentable")
st.markdown("### Predio Fabiola Raquel Sandoval Araya - Colliguay, Chillán")
st.markdown("**Postulación CORFO Activa Inversión - Región de Ñuble**")
st.divider()

DATOS_PREDIO = {"hectareas_totales": 15, "hectareas_actuales": 2, "hectareas_ociosas": 13, "consumo_mensual_actual": 150000, "tarifa_kwh_copelec": 150}
PROYECTO_ERNC = {"inversion_total": 25000000, "subsidio_corfo": 15000000, "aporte_propio": 10000000, "capacidad_fotovoltaica": 30, "capacidad_eolica": 10, "ahorro_mensual_energia": 100000, "nuevos_ingresos_hectareas": 45000000}

tab1, tab2, tab3, tab4 = st.tabs(["📊 Diagnóstico", "⚡ Solución ERNC", "💰 Proyección Financiera", "📈 Flujo de Caja"])

with tab1:
    st.header("🔍 Situación Actual del Predio")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Superficie Total", "15 há")
    with col2:
        st.metric("En Producción", "2 há", delta="-87%", delta_color="inverse")
    with col3:
        st.metric("Ociosas", "13 há", delta="87% del predio")
    st.warning("⚠️ **Limitación Crítica:** El sistema eléctrico actual requiere cortes manuales. Solo el 13% del predio está en uso.")
    fig = go.Figure(data=[go.Bar(name="En Uso", x=["Actual"], y=[2], marker_color="red"), go.Bar(name="Ociosa", x=["Actual"], y=[13], marker_color="orange"), go.Bar(name="Con ERNC", x=["Proyectado"], y=[15], marker_color="green")])
    fig.update_layout(title="Comparación de Superficie Productiva", yaxis_title="Hectáreas", barmode="stack", height=400)
    st.plotly_chart(fig, use_container_width=True)
    col1, col2 = st.columns(2)
    with col1:
        kwh_mensual = DATOS_PREDIO["consumo_mensual_actual"] / DATOS_PREDIO["tarifa_kwh_copelec"]
        st.metric("Consumo Mensual", f"{kwh_mensual:.0f} kWh", delta=f"${DATOS_PREDIO['consumo_mensual_actual']:,} CLP")
    with col2:
        consumo_anual = DATOS_PREDIO["consumo_mensual_actual"] * 12
        st.metric("Gasto Anual", f"${consumo_anual:,} CLP", delta="Solo 2 hectáreas", delta_color="inverse")

with tab2:
    st.header("⚡ Sistema Híbrido de Energías Renovables")
    st.success("✅ **Solución:** Sistema híbrido Fotovoltaico (30kW) + Eólico (10kW) + Gestión Inteligente")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("☀️ Solar", "30 kW")
    with col2:
        st.metric("💨 Eólico", "10 kW")
    with col3:
        st.metric("🔋 Total", "40 kW")
    st.subheader("📦 Componentes del Sistema")
    componentes = pd.DataFrame({"Componente": ["Paneles Solares", "Aerogenerador", "Baterías", "Inversor", "Gestión de Carga", "Instalación"], "Cantidad": ["100 paneles", "1 unidad", "80 kWh", "1 unidad", "1 sistema", "1 servicio"], "Inversión (CLP)": [12000000, 8000000, 3000000, 1000000, 500000, 500000]})
    st.dataframe(componentes, use_container_width=True, hide_index=True)
    fig = px.pie(componentes, values="Inversión (CLP)", names="Componente", title="Distribución de la Inversión")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.header("💰 Análisis Financiero del Proyecto")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Inversión Total", f"${PROYECTO_ERNC['inversion_total']:,}")
    with col2:
        st.metric("Subsidio CORFO (60%)", f"${PROYECTO_ERNC['subsidio_corfo']:,}")
    with col3:
        st.metric("Aporte Propio (40%)", f"${PROYECTO_ERNC['aporte_propio']:,}")
    fig = go.Figure(data=[go.Pie(labels=["Subsidio CORFO", "Aporte Propio"], values=[PROYECTO_ERNC["subsidio_corfo"], PROYECTO_ERNC["aporte_propio"]], hole=0.4)])
    fig.update_layout(title="Estructura de Financiamiento", height=400)
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("📊 Proyección de Ingresos")
    ingresos_actuales = 20000000
    ingresos_proyectados = 150000000
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Ingresos Actuales", f"${ingresos_actuales:,}")
    with col2:
        st.metric("Ingresos Proyectados", f"${ingresos_proyectados:,}", delta="+650%")
    with col3:
        incremento = ingresos_proyectados - ingresos_actuales
        st.metric("Incremento Anual", f"${incremento:,}")

with tab4:
    st.header("📈 Flujo de Caja Proyectado (10 años)")
    años = list(range(0, 11))
    flujo_ano_0 = -PROYECTO_ERNC["aporte_propio"]
    ahorro_anual = PROYECTO_ERNC["ahorro_mensual_energia"] * 12
    ingresos_nuevos = PROYECTO_ERNC["nuevos_ingresos_hectareas"]
    costos_mant = 500000
    flujo_anual = ahorro_anual + ingresos_nuevos - costos_mant
    flujos = [flujo_ano_0] + [flujo_anual] * 10
    flujo_acumulado = [sum(flujos[:i+1]) for i in range(len(flujos))]
    df_flujo = pd.DataFrame({"Año": años, "Flujo Anual": flujos, "Flujo Acumulado": flujo_acumulado})
    fig = go.Figure()
    fig.add_trace(go.Bar(x=df_flujo["Año"], y=df_flujo["Flujo Anual"], name="Flujo Anual", marker_color=["red" if x < 0 else "green" for x in df_flujo["Flujo Anual"]]))
    fig.add_trace(go.Scatter(x=df_flujo["Año"], y=df_flujo["Flujo Acumulado"], name="Flujo Acumulado", line=dict(color="orange", width=3), mode="lines+markers"))
    fig.update_layout(title="Flujo de Caja Proyectado", xaxis_title="Año", yaxis_title="Monto (CLP)", height=500, hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("📊 Indicadores Financieros")
    tasa_descuento = 0.08
    van = sum([flujos[i] / (1 + tasa_descuento)**i for i in range(len(flujos))])
    for i, acum in enumerate(flujo_acumulado):
        if acum > 0:
            periodo_recuperacion = i
            break
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("VAN (10 años)", f"${van:,.0f}")
    with col2:
        st.metric("Payback", f"{periodo_recuperacion} meses")
    with col3:
        roi = (flujo_acumulado[-1] / abs(flujo_ano_0)) * 100
        st.metric("ROI (10 años)", f"{roi:.0f}%")
    with col4:
        st.metric("Utilidad Total", f"${flujo_acumulado[-1]:,.0f}")
    st.success(f"✅ **Conclusión:** El proyecto se recupera en {periodo_recuperacion} meses con un ROI de {roi:.0f}% en 10 años.")

with st.sidebar:
    st.header("📄 Información del Proyecto")
    st.markdown("""**Propietaria:** Fabiola Raquel Sandoval Araya | RUT: 12.549.783-7 | **Ubicación:** Colliguay, Chillán | **Consultor:** José Antonio Eyzaguirre Romero - Makey E.I.R.L. | RUT: 77.044.017-3 | **Programa:** CORFO Activa Inversión | **Fecha:** Febrero 2026 | **Proveedor Energía:** COPELEC""")

st.divider()
st.markdown("*Presentación Técnica - Proyecto ERNC | Febrero 2026*")