# Gitea Actions Workshop

實驗室 Gitea Actions 的範例專案：透過 workflow 排隊執行實驗，訓練期間保留 GPU（GPU lease），結果紀錄到實驗室的 W&B。

## 事前設定

1. 在 W&B 網頁產生自己的 API key。
2. Gitea > 個人頭像 > 設定 > Actions > Secrets，新增 `WANDB_API_KEY`。Secret 在 log 中會被遮蔽，你所有的 repository 都能使用。
3. W&B 伺服器網址由管理員設定為變數 `WANDB_BASE_URL`，不用自己填。

## 執行

1. `git remote set-url origin <Gitea repository>`，push 到 Gitea。
2. 到 repository 的 Actions 頁面，選 Lab Experiment Pipeline > Run Workflow。
3. 填入參數，以及訓練要保留的 GPU 記憶體 `vram`（例如 `4G`）。
4. 執行期間可在資源狀態頁面看到你的 GPU lease；結束後結果會出現在 W&B，`results/` 會存成 artifact。

## 修改成自己的實驗

- 把 `src/train.py` 的模擬迴圈換成真正的訓練程式，依實際用量調整 `vram`。
- 在 workflow 的 `inputs:` 加參數（`description`、`required`、`default`，型別可用 `choice`、`boolean`），再用 `--參數` 傳給 `train.py`。
- 主機上直接跑短測試時，用 `GPU=4G uv run src/train.py` 保留 GPU。

## 依賴套件的 cache

所有人的 job 共用實驗室主機上同一份 uv cache，別人下載過的套件（例如 PyTorch）不用再下載，第一次執行也會比較快。

- workflow 裡 `setup-uv` 的 `cache-local-path: /uv-cache` 要保留，每個專案都是同一行，不用修改。少了它不會出錯，但每次都會重新下載。
- 不要加 `enable-cache: true`：它會把 cache 打包上傳，還會在 job 結束後清掉共用的 cache。
- 想確認有沒有用到共用 cache，可以在 `uv sync` 前加一行 `uv cache dir`，log 應該印出 `/uv-cache`。
