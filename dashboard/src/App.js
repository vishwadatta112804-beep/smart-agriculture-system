import React, { useEffect, useState } from "react";
import {
  Line
} from "react-chartjs-2";
import {
  Chart as ChartJS,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Title,
  Tooltip,
  Legend
} from "chart.js";

ChartJS.register(
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
  Title,
  Tooltip,
  Legend
);

function App() {
  const [data, setData] = useState([]);

  // 🔄 Fetch from AWS API
  useEffect(() => {
    fetch("https://dkgi826ibb.execute-api.ap-south-1.amazonaws.com/prod/data")
      .then((res) => res.json())
      .then((json) => {
        console.log("API DATA:", json);
        setData(json);
      })
      .catch((err) => console.error(err));
  }, []);

  const labels = data.map((item) =>
    new Date(item.Timestamp).toLocaleTimeString()
  );

  const humidityData = {
    labels,
    datasets: [
      {
        label: "Humidity (%)",
        data: data.map((d) => d.humidity),
        borderColor: "blue",
        fill: false,
      },
    ],
  };

  const soilData = {
    labels,
    datasets: [
      {
        label: "Soil Moisture (%)",
        data: data.map((d) => d.soil_moisture),
        borderColor: "green",
        fill: false,
      },
    ],
  };

  const tempData = {
    labels,
    datasets: [
      {
        label: "Temperature (°C)",
        data: data.map((d) => d.temperature),
        borderColor: "red",
        fill: false,
      },
    ],
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>🌾 Smart Farm Dashboard</h1>

      <h2>Humidity</h2>
      <Line data={humidityData} options={{ scales: { y: { min: 0, max: 100 } } }} />

      <h2>Soil Moisture</h2>
      <Line data={soilData} options={{ scales: { y: { min: 0, max: 100 } } }} />

      <h2>Temperature</h2>
      <Line data={tempData} options={{ scales: { y: { min: -100, max: 100 } } }} />
    </div>
  );
}

export default App;