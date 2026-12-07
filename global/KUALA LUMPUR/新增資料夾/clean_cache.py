import json

CACHE_FILE = "usp_cache.json"
TARGET_CITIES = ["大阪", "哈爾濱", "峴港", "廣州"]

def clean_cache():
    try:
        # 讀取現有的快取檔案
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            usp_cache = json.load(f)
            
        initial_usp_count = len(usp_cache.get('usps', {}))
        
        # 尋找包含目標城市的行程金鑰 (Key)
        keys_to_delete = []
        for key in usp_cache.get('usps', {}).keys():
            if any(city in key for city in TARGET_CITIES):
                keys_to_delete.append(key)
                
        # 刪除對應的行程
        for key in keys_to_delete:
            del usp_cache['usps'][key]
            
        # 順便清理 cities 字典中的紀錄
        for city in TARGET_CITIES:
            if city in usp_cache.get('cities', {}):
                del usp_cache['cities'][city]
                
        # 將清理後的資料存回 JSON
        with open(CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(usp_cache, f, ensure_ascii=False, indent=4)
            
        print(f"✅ 清理完成！")
        print(f"已刪除 {len(keys_to_delete)} 筆與 {TARGET_CITIES} 相關的行程。")
        print(f"行程總數由 {initial_usp_count} 筆減少至 {len(usp_cache.get('usps', {}))} 筆。")
        print("現在你可以重新執行 trip.py 了！")
        
    except FileNotFoundError:
        print(f"找不到 {CACHE_FILE}，請確認檔案路徑是否正確。")
    except Exception as e:
        print(f"發生錯誤: {e}")

if __name__ == "__main__":
    clean_cache()