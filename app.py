import streamlit as st

# --- Configuración de la Página ---
st.set_page_config(
    page_title="VTO - Tienda de Tecnología",
    page_icon="📱",
    layout="wide"
)

# --- Funciones Auxiliares ---
def encontrar_producto(producto_id):
    """Encuentra un producto por su ID."""
    for p in productos:
        if p["id"] == producto_id:
            return p
    return None

# --- Estado de la Aplicación (Carrito) ---
if 'carrito' not in st.session_state:
    st.session_state.carrito = []

# --- Datos de Productos (simulando una base de datos) ---
productos = [
    {
        "id": "prod1", "nombre": "Smartphone VTO-X1", "descripcion": "El último modelo, 256GB.", "precio": 799.99, "imagen": "https://i.imgur.com/E64O2EC.jpeg"
    },
    {
        "id": "prod2", "nombre": "Auriculares VTO-Pods", "descripcion": "Cancelación de ruido activa.", "precio": 149.99, "imagen": "https://i.imgur.com/tSxa4n5.jpeg"
    },
    {
        "id": "prod3", "nombre": "Cargador VTO-Charge", "descripcion": "Carga rápida de 65W.", "precio": 49.99, "imagen": "https://i.imgur.com/s1f2sFr.jpeg"
    },
    {
        "id": "prod4", "nombre": "Smartwatch VTO-Fit", "descripcion": "Monitorea tu salud y actividad.", "precio": 249.99, "imagen": "https://i.imgur.com/E8W8r9T.jpeg"
    },
    {
        "id": "prod5", "nombre": "Funda VTO-Shield", "descripcion": "Máxima protección para tu VTO-X1.", "precio": 29.99, "imagen": "https://i.imgur.com/kEw2w9o.jpeg"
    },
    {
        "id": "prod6", "nombre": "Batería VTO-Power", "descripcion": "10,000mAh de capacidad.", "precio": 39.99, "imagen": "https://i.imgur.com/D2zL9aC.jpeg"
    }
]

# --- Barra Lateral (Sidebar) para el Carrito ---
with st.sidebar:
    st.header("🛒 Carrito de Compras")

    if not st.session_state.carrito:
        st.write("Tu carrito está vacío.")
    else:
        total = 0
        # Usamos enumerate para tener un índice único para las claves de los botones
        for i, item_id in enumerate(st.session_state.carrito):
            producto_en_carrito = encontrar_producto(item_id)
            if producto_en_carrito:
                total += producto_en_carrito["precio"]
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.text(f"{producto_en_carrito['nombre']}")
                    st.caption(f"${producto_en_carrito['precio']:.2f}")
                with col2:
                    # Usamos un índice único para la clave del botón de eliminar
                    if st.button("🗑️", key=f"del_{item_id}_{i}"):
                        st.session_state.carrito.pop(i)
                        st.experimental_rerun()

        st.markdown("---")
        st.subheader(f"Total: ${total:.2f}")

        if st.button("Comprar Ahora", type="primary", use_container_width=True):
            # Simulación de compra
            st.session_state.compra_exitosa = True
            st.session_state.carrito = [] # Vaciar carrito
            st.experimental_rerun()

# --- Mensaje de Compra Exitosa ---
if 'compra_exitosa' in st.session_state and st.session_state.compra_exitosa:
    st.success("¡Gracias por tu compra! Tu pedido ha sido procesado.")
    del st.session_state.compra_exitosa # Limpiar el estado para que no se muestre de nuevo

# --- Título Principal ---
st.title("Bienvenido a VTO - Tu Tienda de Tecnología")
st.write("Aquí encontrarás los mejores productos tecnológicos al mejor precio.")
st.markdown("---")

# --- Catálogo de Productos ---
st.header("Nuestro Catálogo")

columnas = st.columns(3)
for i, producto in enumerate(productos):
    with columnas[i % 3]:
        st.image(producto["imagen"], use_column_width=True, caption=producto["nombre"])
        st.subheader(producto["nombre"])
        st.write(producto["descripcion"])
        st.write(f"**Precio:** ${producto['precio']:.2f}")
        if st.button("Agregar al Carrito", key=f"add_{producto['id']}"):
            st.session_state.carrito.append(producto['id'])
            st.experimental_rerun()
        st.markdown("---")
