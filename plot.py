import sys
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <csv_file>")
        sys.exit(1)

    csv_file = sys.argv[1]

    # CSV読み込み
    df = pd.read_csv(csv_file)

    required_columns = {"x", "y", "acceleration"}
    if not required_columns.issubset(df.columns):
        print(f"CSVには {required_columns} カラムが必要です")
        sys.exit(1)

    # カラーマップ設定 (-5.0 ～ 0.0 を正規化)
    norm = mcolors.Normalize(vmin=-5.0, vmax=0.0)
    cmap = cm.get_cmap("coolwarm_r")

    colors = []
    for d in df["acceleration"]:
        if d <= -5.0:
            colors.append("red")
        elif d >= 0.0:
            colors.append("blue")
        else:
            colors.append(cmap(norm(d)))

    # 散布図作成
    plt.figure(figsize=(8, 8))
    plt.scatter(df["x"], df["y"], c=colors)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Scatter plot (colored by acceleration)")

    # 保存
    output_file = "scatter.png"
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    print(f"Saved scatter plot as {output_file}")

if __name__ == "__main__":
    main()

