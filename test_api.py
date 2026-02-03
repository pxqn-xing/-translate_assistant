# -*- coding: utf-8 -*-
import requests
import json

def test_translate_api():
    url = "http://localhost:8000/translate"
    
    test_cases = [
        "人工智能正在改变世界",
        "深度学习是机器学习的一个分支",
        "今天天气真好，适合出去散步"
    ]
    
    print("=" * 60)
    print("AI翻译助手 - API 测试")
    print("=" * 60)
    print()
    
    for i, text in enumerate(test_cases, 1):
        print(f"测试 {i}: {text}")
        print("-" * 60)
        
        try:
            response = requests.post(
                url,
                json={"text": text},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print("[成功] 翻译完成")
                print(f"英文翻译: {result['translation']}")
                print(f"关键词: {', '.join(result['keywords'])}")
            else:
                print(f"[失败] 状态码: {response.status_code}")
                print(f"错误信息: {response.text}")
        
        except requests.exceptions.ConnectionError:
            print("[错误] 无法连接到后端服务")
            print("请确保后端服务已启动: http://localhost:8000")
            break
        except Exception as e:
            print(f"[错误] {str(e)}")
        
        print()
    
    print("=" * 60)
    print("测试完成")
    print("=" * 60)

if __name__ == "__main__":
    test_translate_api()
