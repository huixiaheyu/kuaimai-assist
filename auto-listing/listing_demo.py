from DrissionPage import ChromiumPage, ChromiumOptions
import time
from DrissionPage.common import Keys
from DrissionPage.common import Actions

page = ChromiumPage()
iframe = page.get_frame('xpath://iframe[@title="商品中心"]')

iframe.ele('xpath://div[@class="left"]//button[@class="el-button el-button--primary"]').click()

