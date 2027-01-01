from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def make_plots(valid, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    # Plot 1: mean occupied seats by canonical space category.
    means = valid.groupby("space_type")["occupied_seats"].mean().reindex(["quiet","group","computer"])
    fig, ax = plt.subplots(figsize=(7,4))
    means.plot(kind="bar", ax=ax)
    ax.set_title("Mean Occupied Seats by Study-Space Type")
    ax.set_xlabel("Study-space type"); ax.set_ylabel("Mean occupied seats")
    fig.tight_layout(); fig.savefig(output_dir/"mean_occupancy_by_space_type.png", dpi=150); plt.close(fig)
    # Plot 2: mean occupied seats by hour.
    means_hour = valid.groupby("hour")["occupied_seats"].mean().sort_index()
    fig, ax = plt.subplots(figsize=(7,4))
    means_hour.plot(marker="o", ax=ax)
    ax.set_title("Mean Occupied Seats by Hour")
    ax.set_xlabel("Hour"); ax.set_ylabel("Mean occupied seats")
    fig.tight_layout(); fig.savefig(output_dir/"mean_occupancy_by_hour.png", dpi=150); plt.close(fig)
    # Plot 3: noise versus occupancy; missing noise is naturally omitted.
    plot_data = valid.dropna(subset=["noise_db"])
    fig, ax = plt.subplots(figsize=(7,4))
    ax.scatter(plot_data["noise_db"], plot_data["occupied_seats"])
    ax.set_title("Noise Level versus Occupied Seats")
    ax.set_xlabel("Noise (dB)"); ax.set_ylabel("Occupied seats")
    fig.tight_layout(); fig.savefig(output_dir/"noise_vs_occupied_seats.png", dpi=150); plt.close(fig)
