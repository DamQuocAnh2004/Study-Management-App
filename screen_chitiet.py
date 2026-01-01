from kivymd.app import MDApp
from kivy.core.window import Window
KV = '''
<Chitiet_Screen>:
    name: 'chitiet'
    MDFloatLayout:
        MDIconButton:
            id: back
            icon: 'arrow-left'
            pos_hint: {'top': 1}
            on_release:
                root.manager.current = 'lop'
                root.manager.transition.direction = 'up'

        MDLabel:
            id: chuan
            text: 'Chi tiết lớp học'
            pos_hint: {"center_y": 0.9}
            halign: 'center'
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            font_size: '30sp'
            theme_text_color: 'Custom'
            text_color: app.theme_cls.primary_dark

        MDLabel:
            text: 'Tên lớp học:'
            pos: dp(20), chuan.y - dp(40)
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            font_size: '20sp'

        MDLabel:
            id: tenlop
            text: 'Tenlop'
            pos: dp(20), chuan.y - dp(80)
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            font_size: '20sp'
        MDLabel:
            id: tagghichu
            text: 'Ghi chú:'
            pos: dp(20), chuan.y - dp(120)
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            font_size: '20sp'

        MDCard:
            id: cardghichu
            size_hint: (None, None)
            pos: self.x, Window.height - tagghichu.y - self.height - dp(70)
            pos_hint: {'center_x': 0.5}
            width: Window.width - dp(40)
            height: dp(70)
            MDBoxLayout:
                ScrollView: 
                    do_scroll_y: True
                    MDLabel:
                        id: ghichu
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        text: "Mo ta" 
                        size_hint_y: None
                        height: self.texture_size[1]
                        font_size: '15sp'
                    
        MDLabel:
            text: 'Danh sách lịch học:'
            pos: dp(20), tagghichu.y - dp(115)
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            font_size: '20sp'

        MDBoxLayout:
            id: td_lich
            orientation: 'horizontal'
            size_hint: (None, None)
            pos: self.x, Window.height - tagghichu.y - self.height - dp(175)
            pos_hint: {'center_x': 0.5}
            width: Window.width - dp(40)
            height: dp(30)
            md_bg_color: app.theme_cls.primary_light
            MDLabel:
                text: 'Ngày'
                bold: True
                size_hint_x: 0.3
            MDLabel:
                text: 'Bắt đầu'
                bold: True
                size_hint_x: 0.2
            MDLabel: 
                text: 'Kết thúc'
                bold: True
                size_hint_x: 0.2
            MDLabel:
                text: 'Địa điểm'
                bold: True
                size_hint_x: 0.3

        ScrollView:
            size_hint: (None, None)
            height: dp(280)
            width: Window.width - dp(40)
            pos: self.x, dp(20)
            pos_hint: {'center_x': 0.5}
            do_scroll_x: False
            MDGridLayout:
                id: ds_lich
                cols: 1
                size_hint_y: None
                height: self.minimum_height
                spacing: "5dp"
'''

class Chitiet:
    def __init__(self): 
        pass
    def show(self):
        MDApp.get_running_app().root.current = 'chitiet'
        MDApp.get_running_app().root.transition.direction = 'down'
        print("chitiet")