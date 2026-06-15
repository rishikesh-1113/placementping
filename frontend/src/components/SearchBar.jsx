function SearchBar({ company, setCompany, onSearch, loading }) {
  return (
    <div className="search-bar">
      <input
        type="text"
        placeholder="e.g. Google, Amazon, TCS"
        value={company}
        onChange={(e) => setCompany(e.target.value)}
        onKeyDown={(e) => e.key === 'Enter' && onSearch()}
      />
      <button onClick={onSearch} disabled={loading}>
        {loading ? 'Searching...' : 'Search'}
      </button>
    </div>
  )
}

export default SearchBar