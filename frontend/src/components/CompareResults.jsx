import ResultCard from './ResultCard'

function CompareResults({ compareData }) {
  return (
    <div className="compare-results">
      {compareData.map((d, i) => <ResultCard key={i} data={d} />)}
    </div>
  )
}

export default CompareResults