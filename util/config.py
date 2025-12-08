import yaml


# YAML 設定ファイルを読み込む関数
def load_config(file_path: str) -> dict:
    with open(file_path, 'r') as file:
        config = yaml.safe_load(file)
    return config


# 設定内容を表示する関数
def display_config(config: str):
    print(f"app_path: {config['path']['app_path']}")
    print(f"work_dir: {config['path']['work_dir']}")


# メイン処理
if __name__ == "__main__":
    config = load_config('config.yaml')  # ここはパスを適宜調整してください
    print(type(config))
    display_config(config)
