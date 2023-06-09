from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot
import requests
from bs4 import BeautifulSoup

from Resources.Files.JsonConfigFile import jsonConfigObject


class Float(QObject):
    float_messages = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        print("Float Initialized")
        self.esp_ip = jsonConfigObject.get_float()["Address"]

    def fetch(self,url):
        response = requests.get(url, timeout=5)
        return response.content


    @pyqtSlot()
    def do_work(self):
        url = "http://"+str(self.esp_ip)+"/" 
        while True:
            try:
                response = self.fetch(url)
                soup = BeautifulSoup(response, 'html.parser')
                p_tag = soup.find('p')
                h1_tag=soup.find('h1')
                h2_tag=soup.find('h2')
                h3_tag=soup.find('h3')
                if str(h3_tag.text)[4:5]=="0":
                    state="Going Down"
                if str(h3_tag.text)[4:5]=="1":
                    state="Float is Down"
                if str(h3_tag.text)[4:5]=="2":
                    state="Going Up"
                if str(h3_tag.text)[4:5]=="3":
                    state="Float is up"
                content=str(h3_tag.text)[:4]+" " +str(h3_tag.text)[5:]+"\t"+"State" +" "+state
                self.float_messages.emit(str(content))
            except requests.Timeout:
                self.float_messages.emit("Waitting For float Messages")
            except Exception as e:
                self.float_messages.emit(f"Error: {e}")
