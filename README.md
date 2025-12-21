# eseecloud-movie-download

<a id="readme-top"></a>

<!-- PROJECT SHIELDS -->
[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![MIT License][license-shield]][license-url]

<!-- PROJECT LOGO -->
Python + pywinauto により EseeCloud（Windows アプリ）を自動操作し、遠隔カメラの録画ファイルを自動ダウンロードするツールです。
<div align="center">
  <video src=https://github.com/user-attachments/assets/49f97b09-2546-4f1a-a3e4-aa77383d1ca2 width="1080" controls></video>
</div>

※上記動画では、Batch Download押下後の映像は早送りしています。\
※ダウンロード対象時刻を更新しながら操作を何度も繰り返し、指定した時間間隔で動画を連続donwloadします。


<br />
Keyword

* EseeCloud (Windowsアプリ) 自動操作
* RPA (Robotic Process Automation)
* GUI自動操作

<br>


<!-- ABOUT THE PROJECT -->
## About The Project

### Built With

| 項目 | バージョン | Label |
| ---- | ---- | ---- |
| OS | Microsoft Windows 11 Home |[![Windows](https://custom-icon-badges.demolab.com/badge/Windows-0078D6?logo=windows11&logoColor=white)](#)|
| Python | 3.13.9 | [![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](#)|
| OpenCV | 4.12.0.88 | [![OpenCV](https://img.shields.io/badge/OpenCV-27338e?logo=OpenCV&logoColor=white)](#)|
| 画面解像度 | FullHD (1920×1080) | - |
| EseeCloudアプリ | 3.0.8.0 (32bit版推奨) | - |

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- GETTING STARTED -->
## Getting Started

Clone the repo
   ```sh
   git clone https://github.com/horihorim/eseecloud-movie-download.git
   ```

仮想環境の構築
   ```sh
   cd eseecloud-movie-download
   python -m venv env
   .\env\Scripts\activate
   ```

Pythonパッケージのinstall
   ```sh
   pip install -r requirements.txt
   ```

画像を準備
* img\CamName.png
  * EseeCloudアプリのカメラ一覧に表示されるカメラ名のスクリーンショット
* img\CamID.png
  * EseeCloudアプリのカメラ一覧でカメラ名をクリックした後に表示されるCamIDのスクリーンショット

<br>


config.yaml を編集 (.config.yamlのファイル名をconfig.yamlに変更)
   ```sh
   [example]

   path:
     # Path of EseeCloud.exe
     app_path: "C:\\Program Files (x86)\\EseeCloud\\EseeCloud.exe"
     # Path of the working directory of EseeCloud.exe
     work_dir: "C:\\Program Files (x86)\\EseeCloud"
     # Path for file monitoring
     watch_dir: "C:\\Users\\User\\AppData\\Local\\EseeCloud\\data\\video_download"

   param:
     # movie interval
     movie_interval: 20
     # retry num
     retry_num: 30
     # Lower limit (Movie start lower time)
     s_h: 4
     s_m: 30
     # Upper limit (Movie start upper time)
     e_h: 23
     e_m: 0

   log:
     # log output level: "DEBUG", "INFO", "WARNING", "ERROR"
     level: "DEBUG"
   ```

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- USAGE EXAMPLES -->
## Usage

バッチファイルを起動
   ```sh
   cd eseecloud-movie-download
   EseeCloud_Movie_Download.bat
   ```

コマンドプロンプト内でダウンロード開始日時を入力
   ```sh
   動画開始日時(YYYY-MM-DD HH:MM:DD): 2024-11-01 00:00:00
   ```

以下のGUI操作が自動実行される
* EseeCloud の GUI を自動操作
  * 起動
  * ログイン
  * 再生画面への遷移
  * カメラ名・ID の選択
  * 日付選択
  * 時刻入力
  * 動画の Batch Download

途中でツールを終了する場合
  * コマンドプロンプト上でCtrl+C
  * コマンドプロンプトを×で閉じる
  * BatchDownload押下後、動画ダウンロード中にESCキーを押下

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- Features -->
## Features

* ダウンロード完了をファイル監視で検知
  * file_watch.py 内の関数で監視
* ログは log/ に保存
* Retry機能
  * EseeCloudアプリに異常が発生した場合でも再試行
  * Retry回数はconfig.yamlで指定
* 日をまたいで、昨日までの全期間 をダウンロード
* 指定した時間間隔で連続ダウンロード
  * 時間間隔はconfig.yamlで指定
  * ※EseeCloudのバグ(?)により指定間隔通りにdownloadされない場合あり
    * 時間間隔を"20分"に設定した場合、GUI自動操作では\
      例えば10:00:00~10:20:00が自動入力され、動画downloadが始まるが、\
      20分間の動画が正常にdonwloadされないことがある。\
      この場合、次のようなパターンが考えられる
        * EseeCloud上に該当時間帯の映像が一部しかない
        * EseeCloud上では該当時間帯の映像欠落はないが正常にdownloadされない(バグ?)
          * この場合の処理（正常downloadされるまでRetry等）は未対応

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- Important Notes -->
## Important Notes
* EseeCloud アプリを手動で触ると動作が乱れます
  * 処理中は PC を触らないでください
* アプリ UI の変更に弱い
  * EseeCloud のバージョンアップで UI が変わると、ui_operator.py 内の要素名を修正する必要があります
* 動画が存在しない時間帯のとき
  * 次の時間帯に自動で進むため問題ありません

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- Maintenance -->
## Maintenance
* img\monthの年月画像を順次追加していく

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- Troubleshooting -->
## Troubleshooting
* 起動したのに Login ボタンが押せない
  * EseeCloud の UI 読み込みが遅い場合があります。ui_operator.py 内の待ち時間を調整してください
* BatchDownload が反応しない
  * UI が固まっている可能性があります。自動でRetryします
  * retry_num が上限に達すると処理が止まります
* ダウンロードフォルダが検出されない
  * config.yaml の download_dir を確認してください
* 動画がdownloadされない
  * ネットワークの状態を確認する
  * NWカメラのバッテリーが切れを確認する

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- LICENSE -->
## License

Distributed under the project_license. See `LICENSE` for more information.

<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->
<br>


<!-- CONTACT -->
## Contact

Koji Horiuchi - [note URL](https://note.com/koji_horiuchi)


<!-- <p align="right">(<a href="#readme-top">back to top</a>)</p> -->



<!-- ACKNOWLEDGMENTS -->
<!-- ## Acknowledgments

* []()
* []()
* []()

<p align="right">(<a href="#readme-top">back to top</a>)</p> -->



<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[contributors-shield]: https://img.shields.io/github/contributors/horihorim/eseecloud-movie-download.svg?style=for-the-badge
[contributors-url]: https://github.com/horihorim/eseecloud-movie-download/graphs/contributors
[forks-shield]: https://img.shields.io/github/forks/horihorim/eseecloud-movie-download.svg?style=for-the-badge
[forks-url]: https://github.com/horihorim/eseecloud-movie-download/network/members
[stars-shield]: https://img.shields.io/github/stars/horihorim/eseecloud-movie-download.svg?style=for-the-badge
[stars-url]: https://github.com/horihorim/eseecloud-movie-download/stargazers
[issues-shield]: https://img.shields.io/github/issues/horihorim/eseecloud-movie-download.svg?style=for-the-badge
[issues-url]: https://github.com/horihorim/eseecloud-movie-download/issues
[license-shield]: https://img.shields.io/github/license/horihorim/eseecloud-movie-download.svg?style=for-the-badge
[license-url]: https://github.com/horihorim/eseecloud-movie-download/blob/master/LICENSE.txt

<!-- Shields.io badges. You can a comprehensive list with many more badges at: https://github.com/inttter/md-badges -->
