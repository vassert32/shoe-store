export function App() {
  const nav = ["Каталог", "Корзина", "Заказы", "Профиль", "Админ"];
  return (
    <main style={{ fontFamily: "system-ui", padding: "2rem" }}>
      <h1>Shoe Store</h1>
      <p>Интернет-магазин обуви — заглушка клиента.</p>
      <nav style={{ display: "flex", gap: "1rem", marginTop: "1rem" }}>
        {nav.map((label) => (
          <span key={label} style={{ opacity: 0.7 }}>
            {label}
          </span>
        ))}
      </nav>
    </main>
  );
}
