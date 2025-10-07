## AI綠行小幫手（LINE Bot）
一個協助使用者做出更環保通勤選擇的 LINE 小幫手 🚲🌱

本目錄包含 LINE bot 的程式碼、Webhook 設定與部署說明。

功能
- 接收使用者文字訊息
- 回覆互動訊息（未來可加入 AI 推薦路線）

環境變數（範例）
- LINE_CHANNEL_ACCESS_TOKEN=your_access_token
- LINE_CHANNEL_SECRET=your_channel_secret

本地開發
1. 進入目錄：

```bash
cd line-bot
```

2. 建議使用虛擬環境並安裝依賴（本專案使用 Python Flask 範例）

```bash
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

3. 將環境變數放在 `.env`，啟動應用程式

```bash
python app.py
```

Webhook 測試（ngrok）
1. 啟動 ngrok：

```bash
ngrok http 5000
```

2. 在 LINE Developer Console 的 Channel 設定中，將 Webhook URL 設為 `https://<your-ngrok>.ngrok.io/webhook`，並啟用 webhook。

部署（Render 範例）
1. Push 到 GitHub
2. 在 Render 建立 Web Service，連接到該 repo 的 `line-bot` 目錄（或使用 monorepo 支援）
3. 在 Render 環境變數設定中加入：
   - `LINE_CHANNEL_ACCESS_TOKEN`
   - `LINE_CHANNEL_SECRET`
4. 設定啟動命令（例如 `python app.py`）與服務埠

其他說明
- webhook endpoint：`/webhook`
- 如需訊息處理或 AI 推薦，請查看 `chat.py` 中的處理流程。

歡迎提交 Issue 或 Pull Request。若新增第三方整合（例如地圖或點數系統），請在 PR 描述中說明需求與測試方法。
