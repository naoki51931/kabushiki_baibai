import { useEffect, useMemo, useState } from 'react'

const API_BASE = '/api'

export default function App() {
  const [email, setEmail] = useState('demo@example.com')
  const [password, setPassword] = useState('demo12345')
  const [token, setToken] = useState('')
  const [strategies, setStrategies] = useState([])
  const [positions, setPositions] = useState([])
  const [heartbeat, setHeartbeat] = useState('waiting')

  const authHeader = useMemo(() => {
    return token ? { Authorization: `Bearer ${token}` } : {}
  }, [token])

  async function login() {
    const response = await fetch(`${API_BASE}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password })
    })
    const data = await response.json()
    setToken(data.access_token || '')
  }

  async function createStrategy() {
    await fetch(`${API_BASE}/strategies`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', ...authHeader },
      body: JSON.stringify({
        name: 'ma_cross',
        symbol: 'US.AAPL',
        params: { fast: 5, slow: 20 }
      })
    })
    await refreshData()
  }

  async function refreshData() {
    const [s, p] = await Promise.all([
      fetch(`${API_BASE}/strategies`, { headers: authHeader }),
      fetch(`${API_BASE}/trade/positions`, { headers: authHeader })
    ])
    setStrategies(await s.json())
    setPositions(await p.json())
  }

  useEffect(() => {
    const protocol = window.location.protocol === 'https:' ? 'wss' : 'ws'
    const ws = new WebSocket(`${protocol}://${window.location.host}/ws/live`)
    ws.onmessage = (event) => {
      const payload = JSON.parse(event.data)
      setHeartbeat(`${payload.type} @ ${payload.timestamp}`)
    }
    ws.onerror = () => setHeartbeat('ws error')
    return () => ws.close()
  }, [])

  return (
    <main className="page">
      <h1>Kabushiki Demo Trade</h1>
      <p className="badge">moomoo simulate MVP</p>

      <section className="card">
        <h2>Auth</h2>
        <div className="row">
          <input value={email} onChange={(e) => setEmail(e.target.value)} placeholder="email" />
          <input value={password} onChange={(e) => setPassword(e.target.value)} type="password" placeholder="password" />
          <button onClick={login}>Login</button>
        </div>
        <small>token: {token ? 'issued' : 'none'}</small>
      </section>

      <section className="card">
        <h2>Strategy</h2>
        <div className="row">
          <button onClick={createStrategy}>Create MA Strategy</button>
          <button onClick={refreshData}>Refresh</button>
        </div>
        <pre>{JSON.stringify(strategies, null, 2)}</pre>
      </section>

      <section className="card">
        <h2>Positions</h2>
        <pre>{JSON.stringify(positions, null, 2)}</pre>
      </section>

      <section className="card">
        <h2>Live</h2>
        <p>{heartbeat}</p>
      </section>
    </main>
  )
}
