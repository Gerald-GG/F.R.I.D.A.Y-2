import React from 'react';
import './reactor.css';

export default function Reactor({ metrics }) {
  const getGlowStyle = () => {
    if (metrics.cpu_usage > 75) return { boxShadow: "0 0 40px #ff6600", transform: "scale(1.05)" }; // Thermal warning
    if (metrics.memory_usage > 80) return { boxShadow: "0 0 40px #00ff66", transform: "scale(1.02)" }; // High capacity state
    return { boxShadow: "0 0 25px #00f0ff" }; // Standard optimal running baseline
  };

  return (
    <aside className="reactor-sidebar">
      <div className="reactor-container">
        <div className="ring outer-ring"></div>
        <div className="ring inner-ring"></div>
        <div className="reactor-core" style={getGlowStyle()}></div>
      </div>
      <div className="telemetry-readouts">
        <div className="metric">COOLANT GRID (CPU): <span>{metrics.cpu_usage}%</span></div>
        <div className="metric">THERMAL MASS (RAM): <span>{metrics.memory_usage}%</span></div>
        <div className="metric">NET CAPACITY (MB): <span>{metrics.network_io} MB</span></div>
      </div>
    </aside>
  );
}
