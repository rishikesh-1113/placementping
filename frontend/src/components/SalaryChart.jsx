import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts'

const salaryData = [
  { range: '8-12 LPA', count: 12 },
  { range: '12-18 LPA', count: 28 },
  { range: '18-25 LPA', count: 35 },
  { range: '25-35 LPA', count: 20 },
  { range: '35-50 LPA', count: 8 },
  { range: '50+ LPA', count: 3 },
]

const COLORS = ['#4c1d95','#6d28d9','#7c3aed','#8b5cf6','#a78bfa','#c084fc']

export default function SalaryChart({ data }) {
  const chartData = data?.salary_distribution || salaryData

  return (
    <div style={{ background: '#1e1b4b', borderRadius: 12, padding: 24, marginBottom: 24 }}>
      <h3 style={{ color: '#a78bfa', marginBottom: 4, fontSize: 16 }}>Salary Distribution</h3>
      <p style={{ color: '#6b7280', fontSize: 12, marginBottom: 16 }}>Based on reported offers</p>
      <ResponsiveContainer width="100%" height={220}>
        <BarChart data={chartData} margin={{ top: 5, right: 10, left: 0, bottom: 5 }}>
          <XAxis dataKey="range" tick={{ fill: '#9ca3af', fontSize: 11 }} />
          <YAxis tick={{ fill: '#9ca3af', fontSize: 11 }} />
          <Tooltip
            contentStyle={{ background: '#0f0a1e', border: '1px solid #7c3aed', borderRadius: 8 }}
            labelStyle={{ color: '#a78bfa' }}
            itemStyle={{ color: '#e5e7eb' }}
          />
          <Bar dataKey="count" radius={[6, 6, 0, 0]}>
            {chartData.map((_, i) => (
              <Cell key={i} fill={COLORS[i % COLORS.length]} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}