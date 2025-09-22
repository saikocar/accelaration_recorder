import sys
import os
import pandas as pd
import json

def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <csv_directory> [threshold]")
        sys.exit(1)

    input_dir = sys.argv[1]

    # 閾値（デフォルト -5.0）
    threshold = -5.0
    if len(sys.argv) >= 3:
        try:
            threshold = float(sys.argv[2])
        except ValueError:
            print("Invalid threshold value. Using default -5.0")

    if not os.path.isdir(input_dir):
        print(f"Error: {input_dir} is not a valid directory")
        sys.exit(1)

    result = {}

    for file in os.listdir(input_dir):
        if file.endswith(".csv"):
            file_path = os.path.join(input_dir, file)
            try:
                df = pd.read_csv(file_path)

                if "acceleration" not in df.columns:
                    print(f"Warning: {file} に 'acceleration' 列がありません。スキップします。")
                    continue

                count = (df["acceleration"] <= threshold).sum()

                # 拡張子を除いたファイル名を日付キーとする
                date_str = os.path.splitext(file)[0]
                result[date_str] = int(count)

            except Exception as e:
                print(f"Error reading {file}: {e}")

    # JSON出力（上書き許可）
    output_file = "result.json"
    with open(output_file, "w") as f:
        json.dump(result, f, indent=2)

    print(f"Saved result to {output_file} (threshold={threshold})")

if __name__ == "__main__":
    main()

