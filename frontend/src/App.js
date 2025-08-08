import React, { useState, useEffect } from "react";

function App() {
  const [product, setProduct] = useState("");
  const [forecast, setForecast] = useState([]);
  const [expiring, setExpiring] = useState([]);

  const getForecast = async () => {
    const response = await fetch(`http://127.0.0.1:5000/predict?product=${product}`);
    const data = await response.json();
    setForecast(data.forecast);
  };

  const getExpiring = async () => {
    const response = await fetch(`http://127.0.0.1:5000/check_expiry`);
    const data = await response.json();
    setExpiring(data.expiring_soon);
  };

  useEffect(() => {
    getExpiring();
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>SmartStock - Shopkeeper AI</h1>

      <h2>Get Demand Forecast</h2>
      <input
        type="text"
        value={product}
        placeholder="Enter product name"
        onChange={(e) => setProduct(e.target.value)}
      />
      <button onClick={getForecast}>Get Forecast</button>

      <h3>7-Day Forecast</h3>
      <ul>
        {forecast.map((item, index) => (
          <li key={index}>
            {item.ds}: {item.yhat.toFixed(2)}
          </li>
        ))}
      </ul>

      <h2>Expiring Soon</h2>
      <ul>
        {expiring.length === 0 && <li>No products expiring soon.</li>}
        {expiring.map((item, index) => (
          <li key={index}>
            {item.product_name} (Batch {item.batch_id}) expires on {item.expiry_date}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
