import argparse
import json
import os
import time
from pathlib import Path

import wandb


def main():
    parser = argparse.ArgumentParser(description="Lab Experiment")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--lr", type=float, default=0.001)
    parser.add_argument("--model", type=str, default="resnet50")
    args = parser.parse_args()

    # Upload only with both the key (secret) and the lab server address (variable);
    # otherwise record offline. An empty WANDB_BASE_URL would make wandb fail outright.
    if not os.environ.get("WANDB_BASE_URL"):
        os.environ.pop("WANDB_BASE_URL", None)
    if not os.environ.get("WANDB_API_KEY"):
        print("[Warn] 沒有 WANDB_API_KEY（請在 Gitea 個人設定 > Actions > Secrets 新增），改用離線紀錄")
        mode = "offline"
    elif not os.environ.get("WANDB_BASE_URL"):
        print("[Warn] 沒有 WANDB_BASE_URL（請管理員在 Gitea 網站管理 > Actions > Variables 設定），改用離線紀錄")
        mode = "offline"
    else:
        print("[Info] 偵測到 W&B 設定，紀錄會上傳到實驗室的 W&B")
        mode = "online"

    run = wandb.init(
        project="gitea-lab-pipeline",
        name=f"run-{args.model}-lr{args.lr}",
        config=vars(args),
        mode=mode,
    )

    print("-" * 40)
    print(f"[Start] 開始訓練模型: {args.model}")

    # Simulated training: replace this loop with real training code.
    for epoch in range(1, args.epochs + 1):
        loss = 1.0 / epoch
        accuracy = 1.0 - loss
        if epoch % 10 == 0 or epoch == args.epochs:
            print(f"  [Epoch {epoch:3d}/{args.epochs}] Loss: {loss:.4f}")
        wandb.log({"epoch": epoch, "train/loss": loss, "train/accuracy": accuracy})
        time.sleep(0.02)

    # Files under results/ are uploaded as the workflow artifact.
    results = Path("results")
    results.mkdir(exist_ok=True)
    summary = {**vars(args), "final_loss": loss, "final_accuracy": accuracy}
    (results / "metrics.json").write_text(json.dumps(summary, indent=2))

    print("-" * 40)
    run.finish()
    print("[Done] 實驗結束，結果已存到 results/ 並紀錄到 W&B")


if __name__ == "__main__":
    main()
