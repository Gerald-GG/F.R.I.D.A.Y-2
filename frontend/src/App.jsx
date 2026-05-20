import React, { useState, useEffect, useRef } from 'react';
import Reactor from './components/reactor/Reactor';
import { FridayAPI } from './services/api';

export default function App() {
  const [metrics, setMetrics] = useState({ cpu_usage: 0, memory_usage: 0, network_io: 0 });
  const [history, setHistory] = useState([]);
  const [inputVal, setInputVal] = useState('');
  const chatEndRef = useRef(null);

  useEffect(() => {
    const loopTelemetry = async () => {
      try {
        const data = await FridayAPI.fetchTelemetry();
        setMetrics(data);
      } catch (err) { console.warn("Telemetry grid skipped a beat."); }
    };

    const loopLogs = async () => {
      try {
        const logs = await FridayAPI.fetchHistory();
        setHistory(logs);
      } catch (err) { console.warn("Log pipeline sync disconnected."); }
    };

    loopTelemetry();
    loopLogs();
    const tInterval = setInterval(loopTelemetry, 2000);
    const lInterval = setInterval(loopLogs, 4000);

    return () => { clearInterval(tInterval); clearInterval(lInterval); };
  }, []);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [history]);

  const handleExecute = async () => {
    if (!inputVal.trim()) return;
    const command = inputVal;
    setInputVal('');
    try {
      await FridayAPI.sendCommand(command);
      const updatedLogs = await FridayAPI.fetchHistory();
      setHistory(updatedLogs);
    } catch (err) { console.error("Transmission breakdown."); }
  };

  return (
    <div style={{ display: 'flex', width: '100vw', height: '100vh', backgroundColor: '#060a13', overflow: 'hidden', color: '#fff', fontFamily: "'Courier New', monospace" }}>
      <Reactor metrics={metrics} />
      
      <main style={{ flex: 1, display: 'flex', flexDirection: 'column', padding: '25px', boxSizing: 'border-box' }}>
        <header style={{ marginBottom: '20px' }}>
          <h2 style={{ margin: 0, color: '#00f0ff', letterSpacing: '2px' }}>F.R.I.D.A.Y. QUANTUM INTERFACE</h2>
        </header>
        
        <div style={{ flex: 1, background: 'rgba(5, 8, 16, 0.95)', border: '1px solid rgba(0, 240, 255, 0.25)', borderRadius: '4px', padding: '20px', overflowY: 'auto', marginBottom: '20px' }}>
          {history.map((m, idx) => (
            <div key={idx} style={{ marginBottom: '12px', lineHeight: '1.4', color: m.sender === 'friday' ? '#00f0ff' : '#a4b3c6', fontWeight: m.sender === 'friday' ? 'bold' : 'normal' }}>
              <span>[{m.time}]</span> <strong>{m.sender.toUpperCase()}:</strong> {m.text}
            </div>
          ))}
          <div ref={chatEndRef} />
        </div>

        <div style={{ display: 'flex', gap: '15px' }}>
          <input 
            type="text" 
            value={inputVal}
            onChange={(e) => setInputVal(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleExecute()}
            placeholder="Transmit sequence verification protocols..." 
            style={{ flex: 1, background: '#0e1626', border: '1px solid #00f0ff', padding: '15px', color: '#fff', fontFamily: 'inherit', fontSize: '14px' }}
          />
          <button onClick={handleExecute} style={{ background: 'transparent', border: '1px solid #00ff66', color: '#00ff66', padding: '0 30px', cursor: 'pointer', fontFamily: 'inherit', fontWeight: 'bold' }}>
            EXECUTE
          </button>
        </div>
      </main>
    </div>
  );
}
