import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts'
import SalaryChart from './SalaryChart'
import DSAHeatmap from './DSAHeatmap'
function getBadgeClass(status) {
  if (!status) return 'unknown'
  const s = status.toLowerCase()
  if (s.includes('active')) return 'active'
  if (s.includes('inactive')) return 'inactive'
  return 'unknown'
}

const COLORS = ['#7c3aed', '#8b5cf6', '#a78bfa', '#6d28d9', '#9333ea', '#c084fc', '#7e22ce', '#4c1d95']

function ResultCard({ data }) {
  const chartData = data.dsa_topics?.map((topic, i) => ({
    name: topic,
    importance: Math.floor(90 - i * 7)
  })) || []

  return (
    <div className="result">
      <div className="result-header">
        <h2>{data.company}</h2>
        <span className={`badge ${getBadgeClass(data.hiring_status)}`}>
          {data.hiring_status}
        </span>
      </div>

      <div className="stats-grid">
        <div className="stat-box">
          <div className="label">Difficulty</div>
          <div className="value">{data.difficulty}</div>
        </div>
        <div className="stat-box">
          <div className="label">Salary Range</div>
          <div className="value">{data.salary_range}</div>
        </div>
        <div className="stat-box">
          <div className="label">Confidence</div>
          <div className="value">{data.confidence_score}%</div>
          <div className="confidence-bar">
            <div className="confidence-fill" style={{ width: `${data.confidence_score}%` }} />
          </div>
        </div>
        <div className="stat-box">
          <div className="label">Sources</div>
          <div className="value">{data.sources_count ?? '—'} checked</div>
        </div>
      </div>

      <div className="chart-section">
        <h3>DSA Topic Importance</h3>
        <ResponsiveContainer width="100%" height={220}>
          <BarChart data={chartData} layout="vertical" margin={{ left: 20, right: 20 }}>
            <XAxis type="number" domain={[0, 100]} hide />
            <YAxis type="category" dataKey="name" width={130} tick={{ fill: '#94a3b8', fontSize: 12 }} />
            <Tooltip
              contentStyle={{ background: '#13131a', border: '1px solid #1e1e2e', borderRadius: 6 }}
              labelStyle={{ color: '#e2e8f0' }}
              formatter={(val) => [`${val}%`, 'Importance']}
            />
            <Bar dataKey="importance" radius={[0, 4, 4, 0]}>
              {chartData.map((_, i) => <Cell key={i} fill={COLORS[i % COLORS.length]} />)}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="sections">
        <div className="section">
          <h3>Interview Rounds</h3>
          <ul>{data.rounds?.map((r, i) => <li key={i}>{r}</li>)}</ul>
        </div>
        <div className="section">
          <h3>Interview Tips</h3>
          <ul>{data.interview_tips?.map((t, i) => <li key={i}>{t}</li>)}</ul>
        </div>
      </div>

      <div className="roadmap">
        <h3>Study Roadmap</h3>
        <div className="roadmap-grid">
          {['30_days', '60_days', '90_days'].map((phase) => (
            <div className="roadmap-phase" key={phase}>
              <div className="phase-label">{phase.replace('_', ' ').toUpperCase()}</div>
              <ul>{data.roadmap?.[phase]?.map((t, i) => <li key={i}>{t}</li>)}</ul>
            </div>
          ))}
        </div>
    </div>

      <SalaryChart data={data} />
      <DSAHeatmap data={data} />

    </div>
  )
}

export default ResultCard
