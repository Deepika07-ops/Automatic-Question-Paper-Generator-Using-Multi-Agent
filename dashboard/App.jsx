// dashboard/App.jsx
import { useState, useEffect } from 'react';
import { BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis,
         Tooltip, Legend, ResponsiveContainer } from 'recharts';

const COLORS = ['#1E3A5F','#2E75B6','#70AD47','#FFC000','#FF7043','#9C27B0'];

export default function Dashboard() {
  const [data, setData] = useState(null);
  const [stats, setStats] = useState(null);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetch('/results/categorized.json').then(r => r.json()).then(setData);
    fetch('/results/stats.json').then(r => r.json()).then(setStats);
  }, []);

  if (!stats) return <div className='loading'>Loading results...</div>;

  const diffData = Object.entries(stats.by_difficulty).map(([k,v])=>({name:k,count:v}));
  const bloomsData = Object.entries(stats.by_blooms).map(([k,v])=>({name:k,count:v}));
  const subjectData = Object.entries(stats.by_subject).map(([k,v])=>({name:k,count:v}));

  return (
    <div style={{fontFamily:'Segoe UI',padding:'24px',background:'#f5f7fa'}}>
      <h1 style={{color:'#1E3A5F'}}>Question Paper Analysis Dashboard</h1>
      <div style={{display:'grid',gridTemplateColumns:'repeat(4,1fr)',gap:'16px'}}>
        {[
          ['Total Questions', stats.total, '#1E3A5F'],
          ['Duplicates Found', stats.duplicates, '#FF7043'],
          ['Subjects Detected', Object.keys(stats.by_subject).length, '#70AD47'],
          ['Flagged for Review', stats.flagged, '#FFC000']
        ].map(([label, val, color]) => (
          <div key={label} style={{background:'white',padding:'20px',borderRadius:'8px',
               borderLeft:`4px solid ${color}`,boxShadow:'0 2px 8px rgba(0,0,0,0.08)'}}>
            <div style={{color:'#666',fontSize:'14px'}}>{label}</div>
            <div style={{fontSize:'36px',fontWeight:'bold',color}}>{val}</div>
          </div>
        ))}
      </div>
      <div style={{display:'grid',gridTemplateColumns:'1fr 1fr',gap:'16px',marginTop:'24px'}}>
        <div style={{background:'white',padding:'20px',borderRadius:'8px'}}>
          <h3>Difficulty Distribution</h3>
          <ResponsiveContainer width='100%' height={250}>
            <BarChart data={diffData}>
              <XAxis dataKey='name'/><YAxis/>
              <Tooltip/><Bar dataKey='count' fill='#2E75B6'/>
            </BarChart>
          </ResponsiveContainer>
        </div>
        <div style={{background:'white',padding:'20px',borderRadius:'8px'}}>
          <h3>Bloom's Taxonomy Levels</h3>
          <ResponsiveContainer width='100%' height={250}>
            <PieChart>
              <Pie data={bloomsData} dataKey='count' nameKey='name' cx='50%' cy='50%'>
                {bloomsData.map((_, i) => <Cell key={i} fill={COLORS[i%COLORS.length]}/>)}
              </Pie>
              <Tooltip/><Legend/>
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
