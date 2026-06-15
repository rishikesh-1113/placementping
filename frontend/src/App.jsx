import { useState } from 'react'
import axios from 'axios'
import './App.css'
import SearchBar from './components/SearchBar'
import CompareBar from './components/CompareBar'
import ResultCard from './components/ResultCard'
import CompareResults from './components/CompareResults'
import { MOCK_GOOGLE } from './mockData'

const API_URL = 'http://127.0.0.1:8000'
const USE_MOCK = true  // flip to false when demoing to judges

function App() {
  const [company, setCompany] = useState('')
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [compareMode, setCompareMode] = useState(false)
  const [companies, setCompanies] = useState(['', '', ''])
  const [compareData, setCompareData] = useState(null)

  const handleSearch = async () => {
    if (!company.trim()) return
    setLoading(true); setError(null); setData(null)
    if (USE_MOCK) {
      setTimeout(() => { setData(MOCK_GOOGLE); setLoading(false) }, 800)
      return
    }
    try {
      const res = await axios.post(`${API_URL}/search`, { company })
      setData(res.data.data)
    } catch { setError('Search failed. Try again.') }
    finally { setLoading(false) }
  }

  const handleCompare = async () => {
    const valid = companies.filter(c => c.trim())
    if (valid.length < 2) return
    setLoading(true); setError(null); setCompareData(null)
    if (USE_MOCK) {
      setTimeout(() => { setCompareData([MOCK_GOOGLE, { ...MOCK_GOOGLE, company: valid[1] }]); setLoading(false) }, 1000)
      return
    }
    try {
      const res = await axios.post(`${API_URL}/compare`, { companies: valid })
      setCompareData(res.data.comparison)
    } catch { setError('Compare failed. Try again.') }
    finally { setLoading(false) }
  }

  return (
    <div className="app">
      <div className="header">
        <h1>PlacementPing 🚀</h1>
        <p>Real-time AI placement intel for Indian CS students</p>
      </div>

      <div className="mode-toggle">
        <button onClick={() => setCompareMode(false)} className={!compareMode ? 'active' : ''}>Search</button>
        <button onClick={() => setCompareMode(true)} className={compareMode ? 'active' : ''}>Compare</button>
      </div>

      {!compareMode
        ? <SearchBar company={company} setCompany={setCompany} onSearch={handleSearch} loading={loading} />
        : <CompareBar companies={companies} setCompanies={setCompanies} onCompare={handleCompare} loading={loading} />
      }

      {error && <p className="error">{error}</p>}

      {loading && (
        <div className="loading">
          <div className="spinner" />
          <p>Agent researching {compareMode ? 'companies' : company}...</p>
        </div>
      )}

      {data && !loading && <ResultCard data={data} />}
      {compareData && !loading && <CompareResults compareData={compareData} />}
    </div>
  )
}

export default App