import sys
from chat import chat

def main():
    if len(sys.argv) < 2:
        print("需要輸入訊息")
        sys.exit(1)

    message = sys.argv[1]
    system_prompt = "你是一位交通規畫專家，使用者會告訴你他平常的交通路線，如果交通壅塞，請給出替代路線。請使用繁體中文回答所有問題"
    
    try:
        response, _ = chat(message, system=system_prompt)
        print(response)
    except Exception as e:
        print(f"發生錯誤：{str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()