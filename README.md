## AI綠行小幫手
一個協助使用者做出更環保通勤選擇的 LINE 小幫手 🚲🌱  
本專案參加 2025 技職盃 MAKERTHON #黑客松【永續交通小幫手】主題。

## 功能
- 接收使用者文字訊息
- 回覆互動回應（未來可加上 AI 推薦路線）

## 部署方式（Render）
1. Fork 或 clone 本專案
2. 新增 `.env` 檔案，填入你的 LINE channel credentials
3. Push 到 GitHub
4. 在 [Render.com](https://render.com) 建立一個 Web Service
5. 在 Render 的環境變數設定中加入：
   - `LINE_CHANNEL_ACCESS_TOKEN`
   - `LINE_CHANNEL_SECRET`
6. 設定 `/webhook` 為 LINE Messaging API 的 webhook URL
