# 當選人照片

把照片上傳到這個資料夾，檔名用當選人姓名的官方英文拼音（全小寫、以連字號分隔），網頁的互動板塊圖會自動顯示。

- 格式：`.jpg` 或 `.png`（例如 `chiang-wan-an.jpg` 或 `chiang-wan-an.png`）
- 建議：正方形、臉部置中，寬度 300–600 像素，檔案 200 KB 以內
- 沒有照片的縣市會顯示灰色的預設頭像
- 每上傳一張，請在 `credits.csv` 那一列填上作者、授權、來源網址；文章最底下的「照片來源」會自動列出

| 縣市 | 當選人 | 檔名 |
|---|---|---|
| 連江縣 | 王忠銘 | `wang-chung-ming.jpg` |
| 臺北市 | 蔣萬安 | `chiang-wan-an.jpg` |
| 基隆市 | 謝國樑 | `hsieh-kuo-liang.jpg` |
| 桃園市 | 張善政 | `chang-san-cheng.jpg` |
| 新北市 | 李四川 | `lee-shu-chuan.jpg` |
| 新竹市 | 高虹安 | `kao-hung-an.jpg` |
| 新竹縣 | 鄭朝方 | `cheng-chao-fang.jpg` |
| 宜蘭縣 | 林國漳 | `lin-kuo-chang.jpg` ⚠️ |
| 金門縣 | 陳玉珍 | `chen-yu-jen.jpg` |
| 苗栗縣 | 鍾東錦 | `chung-tung-chin.jpg` |
| 臺中市 | 何欣純 | `ho-hsin-chun.jpg` |
| 花蓮縣 | 游淑貞 | `yu-shu-chen.jpg` ⚠️ |
| 彰化縣 | 陳素月 | `chen-su-yueh.jpg` |
| 南投縣 | 許淑華 | `hsu-shu-hua.jpg` |
| 澎湖縣 | 陳振中 | `chen-chen-chung.jpg` ⚠️ |
| 雲林縣 | 劉建國 | `liu-chien-kuo.jpg` |
| 嘉義市 | 王美惠 | `wang-mei-hui.jpg` |
| 臺東縣 | 吳秀華 | `wu-hsiu-hua.jpg` |
| 嘉義縣 | 蔡易餘 | `tsai-yi-yu.jpg` |
| 臺南市 | 陳亭妃 | `chen-ting-fei.jpg` |
| 高雄市 | 賴瑞隆 | `lai-jui-lung.jpg` |
| 屏東縣 | 周春米 | `chou-chun-mi.jpg` |

⚠️ 尚未查到官方英文拼音，暫依威妥瑪拼音；若查到正式拼法，請一併修改 `credits.csv` 第一欄與 `index.html` 裡的對應代碼。

## 調整大頭照比例

打開網站網址後面加上 `#adjust`（例如 `https://lucas67chao.github.io/taiwan-election-2026/#adjust`），板塊圖下方會出現調整面板。每張照片都有「縮放」「水平」「垂直」三個滑桿和「底色」選擇器（縮放可小於 1，邊緣自動淡出，周圍以底色補滿；底色填 auto 會自動取照片背景色），調好後按「複製」，把內容貼到 `photos/framing.csv` 存檔即可。沒有列在 `framing.csv` 的照片用預設值（縮放 1、水平 50、垂直 15、底色 auto）。
