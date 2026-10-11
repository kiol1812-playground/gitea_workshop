import argparse
import os
import time
import json
import wandb

def main():
    parser = argparse.ArgumentParser(description="Lab Experiment")
    parser.add_argument('--epochs', type=int, default=100)
    parser.add_argument('--lr', type=float, default=0.001)
    parser.add_argument('--model', type=str, default='resnet50')
    args = parser.parse_args()

    wandb_key = os.environ.get("WANDB_API_KEY")
    if wandb_key:
        print("[Info] 偵測到 WANDB_API_KEY，正在登入 wandb...")
        wandb.login(key=wandb_key)
    else:
        print("[Error] 未偵測到 WANDB_API_KEY，請確認 Gitea 變數設定。")
        return

    # 初始化 wandb 實驗，這會自動在你的私有伺服器建立專案
    wandb.init(
        project="gitea-lab-pipeline",
        name=f"run-{args.model}-lr{args.lr}",
        config=vars(args)
    )

    print("-" * 40)
    print(f"[Start] 開始訓練模型: {args.model}")
    
    for epoch in range(1, args.epochs + 1):
        simulated_loss = 1.0 / epoch
        simulated_acc = 1.0 - simulated_loss
        
        if epoch % 10 == 0 or epoch == args.epochs:
            print(f"  [Epoch {epoch:3d}/{args.epochs}] Loss: {simulated_loss:.4f}")
        
        # 將每次迭代的數據上傳到 wandb 儀表板畫折線圖
        wandb.log({
            "epoch": epoch,
            "train/loss": simulated_loss,
            "train/accuracy": simulated_acc
        })
        
        time.sleep(0.02) 

    print("-" * 40)
    wandb.finish()
    print("[Done] 實驗結束，資料已上傳至本機 wandb 伺服器。")

if __name__ == "__main__":
    main()

