import requests
from bs4 import BeautifulSoup

url = 'https://www.dlsite.com/maniax/circle/profile/=/maker_id/RG01059653.html'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

response = requests.get(url, headers=headers)
response.encoding = 'utf-8'
soup = BeautifulSoup(response.text, 'html.parser')

work_links = soup.select('a[href*="/work/"]')

print(f"発見した作品: {len(work_links)}件\n")

# 最初の作品の詳細を取得
first_work = work_links[0]
work_url = first_work.get('href')
if not work_url.startswith('http'):
    work_url = 'https://www.dlsite.com' + work_url

print(f"作品URL: {work_url}\n")

# 作品ページにアクセス
work_response = requests.get(work_url, headers=headers)
work_response.encoding = 'utf-8'
work_soup = BeautifulSoup(work_response.text, 'html.parser')

# 作品形式を探す
print("=== 作品形式を探しています ===")
category_elem = work_soup.select_one('th:-soup-contains("作品形式") + td')
if category_elem:
    print(f"見つかった: {category_elem.get_text()}")
else:
    print("見つからない: 別のセレクタを試します")
    
# 全ての th タグを表示
print("\n=== 全てのthタグ ===")
for th in work_soup.select('th')[:10]:
    print(f"- {th.get_text(strip=True)}")