import matplotlib.pyplot as plt
import numpy as np

# Set style for better visuals
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Segoe UI']

# Define the metrics (X-axis)
metrics = ['Depth of\nAnalysis', 'Critical\nThinking', 'Long-term\nRetention', 'Speed', 'Info\nRetrieval']

# Proficiency scores (0-10 scale)
# Manual study (2-3 months) - excels at depth, critical thinking, retention but slower
manual_scores = [8.7, 8.9, 8.5, 4.2, 5.0]

# AI-Assisted study - excels at speed and retrieval, good but slightly lower on deep analysis
ai_scores = [7.2, 6.8, 6.0, 9.3, 9.5]

# Create figure and axis
fig, ax = plt.subplots(figsize=(12, 6.5), dpi=120)
fig.patch.set_facecolor('#f0f4fa')

# X positions
x = np.arange(len(metrics))

# Line width and marker settings
line_width = 2.8
marker_size = 120

# Plot Manual Study (Blue solid line)
line1, = ax.plot(x, manual_scores, 
                 color='#2c6e9e', 
                 marker='o', 
                 markersize=9,
                 markerfacecolor='white',
                 markeredgewidth=2.5,
                 markeredgecolor='#2c6e9e',
                 linestyle='-', 
                 linewidth=line_width, 
                 label='Manual (2-3 Months)')

# Plot AI-Assisted (Orange dashed line)
line2, = ax.plot(x, ai_scores, 
                 color='#e67e22', 
                 marker='s', 
                 markersize=9,
                 markerfacecolor='white',
                 markeredgewidth=2.5,
                 markeredgecolor='#e67e22',
                 linestyle='--', 
                 linewidth=line_width, 
                 label='AI-Assisted')

# Customize the chart
ax.set_ylim(0, 10.5)
ax.set_yticks(np.arange(0, 11, 1))
ax.set_yticklabels([str(i) for i in range(0, 11)], fontsize=10)
ax.set_ylabel('Proficiency Level', fontsize=13, fontweight='semibold', labelpad=12)

# X-axis configuration
ax.set_xticks(x)
ax.set_xticklabels(metrics, fontsize=11, fontweight='medium')
ax.set_xlabel('Knowledge Metrics', fontsize=13, fontweight='semibold', labelpad=10)

# Add a horizontal grid for better readability
ax.grid(True, linestyle=':', alpha=0.6, axis='y', color='#a0b8c8')
ax.set_axisbelow(True)

# Set background color
ax.set_facecolor('#fefefe')

# Add title with styling
ax.set_title('📊 Knowledge Level Comparison: Manual vs. AI Study', 
             fontsize=17, fontweight='bold', pad=22, color='#1a2a3f')

# Add a light subtitle
ax.text(0.5, 1.02, 'Proficiency across 5 core learning dimensions (0-10 scale)',
        transform=ax.transAxes, fontsize=10, ha='center', color='#4a627a', 
        style='italic')

# Add value labels on top of each point for clarity
for i, (manual_val, ai_val) in enumerate(zip(manual_scores, ai_scores)):
    ax.text(i, manual_val + 0.25, f'{manual_val:.1f}', 
            ha='center', va='bottom', fontsize=8.5, fontweight='bold', 
            color='#2c6e9e', alpha=0.9)
    ax.text(i, ai_val - 0.35, f'{ai_val:.1f}', 
            ha='center', va='top', fontsize=8.5, fontweight='bold', 
            color='#e67e22', alpha=0.9)

# Custom legend with enhanced styling
legend = ax.legend(loc='lower right', frameon=True, fancybox=True, shadow=True,
                   fontsize=11, edgecolor='#c0d0dd', facecolor='white', 
                   borderpad=1, labelspacing=1.2)
legend.get_frame().set_alpha(0.92)

# Add small annotation to highlight key differences
ax.annotate('⚡ Speed advantage', xy=(3, 9.3), xytext=(3.4, 9.8),
            arrowprops=dict(arrowstyle='->', color='#e67e22', lw=1.2, alpha=0.7),
            fontsize=8.5, color='#b45f1b', fontweight='medium', ha='left')

ax.annotate('🧠 Deeper critical thinking', xy=(1, 8.9), xytext=(1.6, 9.5),
            arrowprops=dict(arrowstyle='->', color='#2c6e9e', lw=1.2, alpha=0.7),
            fontsize=8.5, color='#1f5582', fontweight='medium', ha='left')

# Optional: shade area between curves to emphasize trade-offs
ax.fill_between(x, manual_scores, ai_scores, alpha=0.08, color='#7f8c8d', 
                label='Performance gap')

# Adjust layout to prevent clipping
plt.tight_layout()

# Add a subtle note at bottom
fig.text(0.5, 0.01, 'Analysis based on simulated proficiency data | Manual study: depth & retention | AI-Assisted: speed & retrieval',
         ha='center', fontsize=8.5, color='#5c6f87', style='italic')

# Show the plot
plt.show()

# Optionally save the figure as a high-quality PNG
# Uncomment the line below if you want to save the chart
# fig.savefig('knowledge_comparison_chart.png', dpi=200, bbox_inches='tight', facecolor='#f0f4fa')