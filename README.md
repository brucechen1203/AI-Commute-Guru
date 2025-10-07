# AI Commute Guru - 永續交通智慧平台

一個整合 LINE Bot 和網頁應用的智慧交通解決方案，幫助使用者做出更環保、更智慧的出行選擇。本專案參加 2025 技職盃 MAKERTHON #黑客松【永續交通小幫手】主題。

## 🌟 專案特色

本專案分為兩個主要部分：LINE Bot 服務和網頁平台，提供全方位的永續交通解決方案。

### 📱 LINE Bot 服務
- 快速查詢交通資訊
- AI 智慧對話
- 個人化路線推薦
- 即時路況通報
- 環保運輸建議

### 🖥️ 網頁平台
- 即時交通資訊整合
- AI 智慧預測分析
- 綠色點數獎勵系統
- 個人化出行管理
- 互動式地圖顯示

## 🛠️ 技術架構

### LINE Bot 服務 (`/line-bot`)
- **主要框架**: Flask
- **AI 模型**: OpenAI
- **部署平台**: Render
- **詳細文檔**: [LINE Bot README](./line-bot/README.md)

### 網頁平台 (`/web`)
- **框架**: Next.js 15.3.1
- **前端技術**: React 19, Tailwind CSS, TypeScript
- **地圖整合**: Leaflet
- **詳細文檔**: [Web Platform README](./web/README.md)

## 📂 專案結構

```
AI-Commute-Guru/
├── line-bot/          # LINE Bot 服務
│   ├── app.py        # 主應用程式
│   ├── chat.py       # 聊天邏輯
│   └── requirements.txt
├── web/              # 網頁平台
│   ├── app/         # Next.js 頁面
│   ├── components/  # React 組件
│   └── public/      # 靜態資源
└── README.md
```

## 🚀 快速開始

### LINE Bot 服務
1. 進入 line-bot 目錄
```bash
cd line-bot
```

2. 安裝依賴
```bash
pip install -r requirements.txt
```

3. 設定環境變數
```bash
# 創建 .env 文件並填入以下資訊
LINE_CHANNEL_ACCESS_TOKEN=your_access_token
LINE_CHANNEL_SECRET=your_channel_secret
OPENAI_API_KEY=your_openai_api_key
```

### 網頁平台
1. 進入 web 目錄
```bash
cd web
```

2. 安裝依賴
```bash
npm install
```

3. 啟動開發服務器
```bash
npm run dev
```

## 🌐 部署指南

### LINE Bot 部署 (Render)
詳細部署步驟請參考 [LINE Bot README](./line-bot/README.md)

### 網頁平台部署 (Vercel)
詳細部署步驟請參考 [Web Platform README](./web/README.md)

## 🌱 永續發展目標

本專案致力於實現聯合國永續發展目標 (SDGs) 中的：
- 目標 11：永續城市與社區
- 目標 13：氣候行動

通過提供智慧交通解決方案，我們希望能夠：
- 減少碳排放
- 優化交通效率
- 促進綠色運輸
- 提升生活品質