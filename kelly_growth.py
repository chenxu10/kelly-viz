"""Kelly Criterion: Expected Log Growth vs Leverage

Mathematical foundation: Maximize E[log(W)] = E[log(1 + l·X)]
where X = +1 (win) with prob q=1-p, X = -1 (loss) with prob p.

Growth rate: G(l) = q·log(1+l) + p·log(1-l)
Kelly optimal: l* = q - p = 1 - 2p (for even odds)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.cm import get_cmap


def kelly_growth(l, p):
    """Expected log growth rate given leverage l and loss prob p.
    
    G(l) = (1-p)·log(1+l) + p·log(1-l)
    
    Args:
        l: Leverage/bet fraction ∈ [0, 1]
        p: Probability of losing ∈ [0, 1]
    
    Returns:
        Expected log growth rate (nats)
    """
    q = 1 - p
    # Clip to avoid log(0) at boundaries
    l = np.clip(l, 1e-10, 1 - 1e-10)
    return q * np.log(1 + l) + p * np.log(1 - l)


def kelly_optimal(p):
    """Kelly optimal leverage: l* = 1 - 2p"""
    return max(0.0, min(1.0, 1 - 2*p))


def create_kelly_plot(save_path='kelly_growth.png'):
    """Generate Kelly criterion growth rate visualization.
    
    Shows expected log growth vs leverage for different loss probabilities.
    Red dots indicate Kelly optimal points.
    """
    fig, ax = plt.subplots(figsize=(10, 7))
    
    # Leverage range [0, 1]
    l = np.linspace(0.001, 0.999, 200)
    
    # Loss probabilities to visualize (6 values matching legend)
    p_values = [0, 0.1, 0.2, 0.3, 0.4, 0.5]
    
    # Color map from blue (p=0) to red (p=0.5)
    cmap = get_cmap('RdYlBu_r')
    colors = [cmap(i / (len(p_values) - 1)) for i in range(len(p_values))]
    
    for i, p in enumerate(p_values):
        # Calculate growth rate
        g = kelly_growth(l, p)
        
        # Plot curve
        line, = ax.plot(l, g, color=colors[i], linewidth=1.5, alpha=0.8)
        
        # Mark Kelly optimal with red dot
        l_star = kelly_optimal(p)
        if l_star > 0:
            g_star = kelly_growth(l_star, p)
            ax.plot(l_star, g_star, 'ro', markersize=6)
        
        # Add to legend for selected values
        if p in [0, 0.1, 0.2, 0.3, 0.4, 0.5]:
            line.set_label(f'p={p:.2f}')
    
    # Add diagonal reference line y = l (G = l when p=0)
    ax.plot([0, 1], [0, 1], 'k--', alpha=0.3, linewidth=1)
    
    # Formatting
    ax.set_xlabel('Leverage (bet fraction)', fontsize=12)
    ax.set_ylabel('Expected log growth rate', fontsize=12)
    ax.set_title('Kelly Criterion: Growth Rate vs Leverage\n' + 
                 r'$G(l) = (1-p)\log(1+l) + p\log(1-l)$',
                 fontsize=13)
    
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.8, 1.1)
    ax.axhline(y=0, color='k', linewidth=0.5, alpha=0.3)
    ax.grid(True, alpha=0.3)
    ax.legend(loc='right', bbox_to_anchor=(1.15, 0.5), title='Loss prob p')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    print(f"Saved: {save_path}")
    plt.close()
    
    return save_path


if __name__ == '__main__':
    create_kelly_plot()
    
    # Print key values for verification
    print("\nKelly Optimal Values:")
    for p in [0, 0.1, 0.2, 0.3, 0.4, 0.5]:
        l_star = kelly_optimal(p)
        if p == 0:
            g_star = np.log(2)  # When p=0, max growth at l=1 is log(2)
        else:
            g_star = kelly_growth(l_star, p)
        print(f"  p={p:.2f}: l*={l_star:.3f}, G(l*)={g_star:.4f}")
