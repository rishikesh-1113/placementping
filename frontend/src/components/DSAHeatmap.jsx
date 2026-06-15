const topics = [
  { name: 'Arrays', weight: 95 },
  { name: 'Trees', weight: 88 },
  { name: 'Graphs', weight: 82 },
  { name: 'DP', weight: 78 },
  { name: 'Strings', weight: 72 },
  { name: 'Heaps', weight: 65 },
  { name: 'Backtracking', weight: 60 },
  { name: 'Linked List', weight: 55 },
  { name: 'Tries', weight: 48 },
  { name: 'Bit Manip', weight: 40 },
  { name: 'Sliding Window', weight: 70 },
  { name: 'Two Pointers', weight: 68 },
]

function getColor(weight) {
  if (weight >= 85) return { bg: '#4c1d95', text: '#e9d5ff' }
  if (weight >= 70) return { bg: '#6d28d9', text: '#ede9fe' }
  if (weight >= 55) return { bg: '#7c3aed', text: '#ede9fe' }
  if (weight >= 40) return { bg: '#8b5cf6', text: '#f5f3ff' }
  return { bg: '#1e1b4b', text: '#a78bfa' }
}

export default function DSAHeatmap({ data }) {
  const heatmapData = data?.dsa_heatmap || topics

  return (
    <div style={{ background: '#1e1b4b', borderRadius: 12, padding: 24, marginBottom: 24 }}>
      <h3 style={{ color: '#a78bfa', marginBottom: 4, fontSize: 16 }}>DSA Topic Heatmap</h3>
      <p style={{ color: '#6b7280', fontSize: 12, marginBottom: 16 }}>Darker = asked more frequently</p>
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10 }}>
        {heatmapData.map((topic, i) => {
          const { bg, text } = getColor(topic.weight)
          return (
            <div
              key={i}
              style={{
                background: bg,
                color: text,
                borderRadius: 8,
                padding: '10px 16px',
                fontSize: 13,
                fontWeight: 500,
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
                gap: 4,
                minWidth: 90,
                cursor: 'default',
                transition: 'transform 0.15s',
              }}
              onMouseEnter={e => e.currentTarget.style.transform = 'scale(1.06)'}
              onMouseLeave={e => e.currentTarget.style.transform = 'scale(1)'}
            >
              <span>{topic.name}</span>
              <span style={{ fontSize: 11, opacity: 0.75 }}>{topic.weight}%</span>
            </div>
          )
        })}
      </div>
      <div style={{ display: 'flex', gap: 8, marginTop: 16, alignItems: 'center' }}>
        <span style={{ color: '#6b7280', fontSize: 11 }}>Less frequent</span>
        {['#1e1b4b','#8b5cf6','#7c3aed','#6d28d9','#4c1d95'].map((c, i) => (
          <div key={i} style={{ width: 20, height: 12, background: c, borderRadius: 3 }} />
        ))}
        <span style={{ color: '#6b7280', fontSize: 11 }}>More frequent</span>
      </div>
    </div>
  )
}
