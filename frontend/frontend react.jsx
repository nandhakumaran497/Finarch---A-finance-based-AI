// frontend/src/App.js
import React, { useState, useEffect } from 'react';

function App() {
  const [transactions, setTransactions] = useState([]);
  const [newTx, setNewTx] = useState({ date: '', description: '', amount: '' });
  const [score, setScore] = useState(null);
  const [forecast, setForecast] = useState(null);

  // Load transactions on mount
  useEffect(() => {
    fetch('/transactions/')
      .then(res => res.json())
      .then(data => setTransactions(data));
  }, []);

  // Handler to add a new transaction
  const handleCreate = () => {
    fetch('/transactions/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        date: newTx.date,
        description: newTx.description,
        amount: parseFloat(newTx.amount)
      })
    })
    .then(res => res.json())
    .then(data => setTransactions([...transactions, data]));
  };

  // Handler to get a score for the new transaction
  const handleScore = () => {
    fetch('/score/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ description: newTx.description, amount: parseFloat(newTx.amount) })
    })
    .then(res => res.json())
    .then(data => setScore(data.score));
  };

  // Handler to forecast next spending based on last 2 amounts
  const handleForecast = () => {
    const amounts = transactions.map(tx => tx.amount);
    const history = amounts.slice(-2);
    fetch('/forecast/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ history })
    })
    .then(res => res.json())
    .then(data => setForecast(data.forecast));
  };

  return (
    <div>
      <h1>Finance-AI Dashboard</h1>

      <h2>Transactions</h2>
      <ul>
        {transactions.map(tx => (
          <li key={tx.id}>
            {tx.date}: {tx.description} – ${tx.amount}
          </li>
        ))}
      </ul>

      <h3>Add Transaction / Score Calculator</h3>
      <input type="datetime-local" onChange={e => setNewTx({ ...newTx, date: e.target.value })} />
      <input type="text" placeholder="Description" onChange={e => setNewTx({ ...newTx, description: e.target.value })} />
      <input type="number" placeholder="Amount" onChange={e => setNewTx({ ...newTx, amount: e.target.value })} />
      <button onClick={handleCreate}>Add Transaction</button>
      <button onClick={handleScore}>Get Score</button>
      {score !== null && <p>Transaction Score: {score.toFixed(2)}</p>}

      <h3>Forecast</h3>
      <button onClick={handleForecast}>Forecast Next Amount</button>
      {forecast && <p>Forecasted Next: {forecast[0]}</p>}
    </div>
  );
}

export default App;
