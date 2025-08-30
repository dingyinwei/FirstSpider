import json


class UbuntuPipeline(object):

    def __init__(self):
        # 修复：使用文本模式 'w' 而不是二进制模式 'wb'
        self.file = open('itcast.text', 'w', encoding='utf-8')

    def process_item(self, item, spider):
        # 将item对象强制转为字典，该操作只能在scrapy中使用
        item = dict(item)
        # 爬虫文件中提取数据的方法每yield一次，就会运行一次
        # 该方法为固定名称函数
        # 默认使用完管道，需要将数据返回给引擎
        # 1.将字典数据序列化
        '''ensure_ascii=False 将unicode类型转化为str类型，默认为True'''
        json_data = json.dumps(item, ensure_ascii=False, indent=2) + ',\n'

        # 2.将数据写入文件
        if hasattr(self, 'file') and self.file:
            self.file.write(json_data)

        return item

    def close_spider(self, spider):
        # 使用Scrapy推荐的方式关闭文件
        if hasattr(self, 'file') and self.file:
            self.file.close()

    def __del__(self):
        # 添加检查以避免重复关闭
        if hasattr(self, 'file') and self.file and not self.file.closed:
            self.file.close()
