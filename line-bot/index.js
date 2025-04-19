const express = require('express');
const line = require('@line/bot-sdk');
const { spawn } = require('child_process');
require('dotenv').config();

const config = {
  channelAccessToken: process.env.LINE_CHANNEL_ACCESS_TOKEN,
  channelSecret: process.env.LINE_CHANNEL_SECRET,
};

const client = new line.Client(config);
const app = express();

// 調用 Python 聊天功能
async function callPythonChat(message) {
  return new Promise((resolve, reject) => {
    const pythonProcess = spawn('python', ['chat_bridge.py', message]);
    let result = '';

    pythonProcess.stdout.on('data', (data) => {
      result += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
      console.error(`Python Error: ${data}`);
    });

    pythonProcess.on('close', (code) => {
      if (code !== 0) {
        reject(`Python process exited with code ${code}`);
        return;
      }
      resolve(result.trim());
    });
  });
}

app.post('/webhook', line.middleware(config), (req, res) => {
  Promise.all(req.body.events.map(handleEvent))
    .then(result => res.json(result))
    .catch(err => {
      console.error(err);
      res.status(500).end();
    });
});

async function handleEvent(event) {
  if (event.type !== 'message' || event.message.type !== 'text') {
    return Promise.resolve(null);
  }

  try {
    const userMessage = event.message.text;
    const aiResponse = await callPythonChat(userMessage);

    return client.replyMessage(event.replyToken, {
      type: 'text',
      text: aiResponse
    });
  } catch (error) {
    console.error('Error:', error);
    return client.replyMessage(event.replyToken, {
      type: 'text',
      text: '抱歉，系統暫時無法回應，請稍後再試。'
    });
  }
}

const port = process.env.PORT || 3000;
app.listen(port, () => {
  console.log(`🚀 Line bot is running on port ${port}`);
});
