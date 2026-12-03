"""Create report figures from the actual module-only Mochawesome result JSON."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

folder = Path(__file__).resolve().parent / 'reports' / 'role-profile'
report = json.loads((folder / 'role-profile.json').read_text(encoding='utf-8'))
stats = report['stats']
labels = ['Passed', 'Failed', 'Pending', 'Skipped']
counts = [stats.get(k, 0) for k in ['passes', 'failures', 'pending', 'skipped']]
total = stats['tests']
fig, ax = plt.subplots(figsize=(8, 5.8))
fig.subplots_adjust(bottom=.24, top=.86, left=.12, right=.97)
bars = ax.bar(labels, counts, color=['#198754', '#c93434', '#e7ab35', '#7b8794'], width=.6)
ax.bar_label(bars, labels=[f'{v} ({v / total:.1%})' if total else str(v) for v in counts], padding=7, fontsize=12)
ax.set_title('Role and Profile Validation Test Results', fontsize=16, weight='bold', pad=24)
ax.set_ylabel('Number of Cypress tests')
ax.set_xlabel('Test outcome')
ax.set_ylim(0, max(counts + [1]) + 1.2)
ax.yaxis.set_major_locator(MaxNLocator(integer=True))
ax.grid(axis='y', alpha=.2)
ax.set_axisbelow(True)
ax.spines[['top', 'right']].set_visible(False)
fig.text(.5, .025, f'{total} tests | Intentionally seeded validation defects | Registration API mocked\nSource: role-profile.json | Run started: {stats.get("start", "not recorded")}', ha='center', fontsize=9)
target = folder / 'role-profile-results.png'
fig.savefig(target, dpi=200, bbox_inches='tight', facecolor='white')
print(target)
print(dict(zip(labels, counts)))
