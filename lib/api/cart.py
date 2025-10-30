#@File   : .py
#@Time   : 2025/10/3 14:31
#@Author : 
#@Software: PyCharm
from lib.api.baseAPI import BaseAPI


class CartAPI(BaseAPI):
    def __init__(self, token):
        self.token = token
        super().__init__()

    def create_product(self):
        url = "/cart/clear"
        payload = {}
        resp = super().post(endpoint=url, json=payload)
        return resp