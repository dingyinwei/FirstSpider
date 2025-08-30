import scrapy
import json
from FirstSpider.items import FirstspiderItem


class ItcastSpider(scrapy.Spider):
    name = "itcast"
    allowed_domains = ["webapi.sporttery.cn"]

    # 基础URL，不含分页参数
    base_url = "https://webapi.sporttery.cn/gateway/lottery/getHistoryPageListV1.qry"

    def start_requests(self):
        # 初始参数
        params = {
            'gameNo': '85',
            'provinceId': '0',
            'isVerify': '1',
            'pageSize': '30',  # 每页数量
            'pageNo': '1'  # 起始页码
        }

        url = self.base_url + '?' + '&'.join([f"{k}={v}" for k, v in params.items()])
        yield scrapy.Request(url, callback=self.parse, meta={'pageNo': 1})

    def parse(self, response):
        print('URL:', response.url)
        print('Status:', response.status)
        page = response.meta['pageNo']

        try:
            json_data = json.loads(response.text)

            # 获取当前页的数据
            lottery_list = json_data.get('value', {}).get('list', [])

            # 处理当前页的数据
            for lottery in lottery_list:
                item = FirstspiderItem()
                item['content'] = lottery.get('lotteryDrawResult', '')
                # 可以添加更多字段
                # item['date'] = lottery.get('lotteryDrawTime', '')
                # item['issue'] = lottery.get('lotteryGameNum', '')
                yield item

            # 检查是否有更多页面

            total_page = json_data.get('value', {}).get('pages', 0)

            total_count = json_data.get('value', {}).get('total', 0)

            # 如果还有下一页，继续请求
            if page < total_page:
                next_page = page + 1
                params = {
                    'gameNo': '85',
                    'provinceId': '0',
                    'isVerify': '1',
                    'pageSize': '30',
                    'pageNo': str(next_page)
                }

                next_url = self.base_url + '?' + '&'.join([f"{k}={v}" for k, v in params.items()])
                yield scrapy.Request(next_url, callback=self.parse, meta={'pageNo': next_page})
            else:
                print("All pages processed.")

        except json.JSONDecodeError as e:
            print("JSON decode error:", e)
        except Exception as e:
            print("Error processing response:", e)
