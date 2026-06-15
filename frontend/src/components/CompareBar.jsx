function CompareBar({ companies, setCompanies, onCompare, loading }) {
  return (
    <div className="compare-bar">
      {companies.map((c, i) => (
        <input
          key={i}
          type="text"
          placeholder={`Company ${i + 1}`}
          value={c}
          onChange={(e) => {
            const updated = [...companies]
            updated[i] = e.target.value
            setCompanies(updated)
          }}
        />
      ))}
      <button onClick={onCompare} disabled={loading}>
        {loading ? 'Comparing...' : 'Compare'}
      </button>
    </div>
  )
}

export default CompareBar