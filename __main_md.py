from kivymd.app import MDApp
from kivy.lang.builder import Builder
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.label import MDLabel, MDIcon
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRectangleFlatButton, MDIconButton, MDFillRoundFlatButton, MDRoundFlatButton, MDFlatButton
from kivymd.uix.toolbar import MDTopAppBar, MDBottomAppBar
from kivymd.uix.card import MDCard
from kivymd.uix.dialog import MDDialog
from kivymd.uix.datatables import MDDataTable
from kivymd.uix.widget import MDWidget, Widget
from kivymd.uix.screen import MDScreen
from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.transition import MDSlideTransition
from kivymd.uix.list import MDList, ThreeLineIconListItem
from kivymd.uix.filemanager import MDFileManager
from kivy.uix.scrollview import ScrollView
from kivy.metrics import dp
from kivy.clock import Clock
import threading
import time
from datetime import datetime, timedelta
import json
import os
import _ScreenManager
import db_act
from kivy.core.window import Window

Window.size = (360, 640)

KV = _ScreenManager.KV

class Hello_Screen(MDScreen): 
    def on_enter(self):
        Clock.schedule_once(self.to_lich, 5)
    def to_lich(self, dt):
        self.manager.current = 'lich'
        self.manager.transition.direction = 'up'
class Lich_Screen(MDScreen): 
    def on_pre_enter(self):
        self.start_lich()
    def start_lich(self):
        self.ids.matrix_grid.create_matrix()
        self.ids.list_container.create_list()
class Lop_Screen(MDScreen):
    def on_pre_enter(self):
        self.ids.list_container.create_list()
    def reload(self):
        self.ids.list_container.create_list()
class Sukien_Screen(MDScreen):
    def on_pre_enter(self):
        self.ids.list_container.create_list()
    def reload(self):
        self.ids.list_container.create_list()
class Thongbao_Screen(MDScreen):
    def on_pre_enter(self):
        self.ids.list_container.create_list()
class Thongtin_Screen(MDScreen):pass
class Them_Screen(MDScreen): pass
class Them2_Screen(MDScreen): pass
class Chitiet_Screen(MDScreen): 
    n=0
    def show(n):
        Chitiet_Screen.n = n
        MDApp.get_running_app().root.current = 'chitiet'
        MDApp.get_running_app().root.transition.direction = 'down'
        
    def on_pre_enter(self):
        lop, ngay_bd, ngay_kt, ghichu = map(str, MyApp.get_running_app().DB.chitiet_lop(self.n)[0])
        lst = MyApp.get_running_app().DB.lay_bh_theo_ten(lop)
        self.ids.tenlop.text = lop
        self.ids.ghichu.text = 'Lớp học bắt đầu từ ngày ' + ngay_bd + ' đến ngày ' + ngay_kt + '\n' + ghichu
        self.ids.ds_lich.clear_widgets()
        for i in lst:
            row = MDBoxLayout(size_hint_y=None, height="50dp", spacing="10dp")
            row.add_widget(MDLabel(text=i[0], halign='left', size_hint_x=0.3))
            row.add_widget(MDLabel(text=i[1], halign='left', size_hint_x=0.2))
            row.add_widget(MDLabel(text=i[2], halign='left', size_hint_x=0.2))
            row.add_widget(MDLabel(text=i[3], halign='left', size_hint_x=0.3))
            self.ids.ds_lich.add_widget(row)

    def showsk(n):
        ten, diadiem, ngay, gio_bd, gio_kt, ghichu = map(str, MyApp.get_running_app().DB.chitiet_sukien(n))
        content =    f"[color=#000000][b]Tên:[/b] {ten}"
        content += f"\n[color=#000000][b]Địa điểm:[/b] {diadiem}"if diadiem != '' else ''
        content += f"\n[color=#000000][b]Ngày:[/b] {ngay}" 
        content += f"\n[color=#000000][b]Giờ bắt đầu:[/b] {gio_bd}"
        content += f"\n[color=#000000][b]Giờ kết thúc:[/b] {gio_kt}"if gio_kt != '' else ''
        content += f"\n[color=#000000][b]Ghi chú:[/b] {ghichu}"if ghichu != '' else ''
        skdialog = MDDialog(
            title="Chi tiết sự kiện",
            text=content,
            buttons=[
                MDRectangleFlatButton(
                    text="OK",
                    on_release=lambda x: skdialog.dismiss()
                ),
            ],
        )
        skdialog.open()

    def xoa(n):
        xoadialog = MDDialog(
            title="Xóa lớp học",
            text="Bạn có chắc chắn muốn xóa lớp học này?",
            buttons=[
                MDRectangleFlatButton(
                    text="Hủy",
                    on_release=lambda x: xoadialog.dismiss()
                ),
                MDRectangleFlatButton(
                    text="Xóa",
                    on_release=lambda x: (MyApp.get_running_app().DB.xoa_lop(n), xoadialog.dismiss(), MyApp.get_running_app().root.get_screen('lop').reload()),
                ),
            ],
        )
        xoadialog.open()
    def xoask(n):
        xoadialog = MDDialog(
            title="Xóa sự kiện",
            text="Bạn có chắc chắn muốn xóa sự kiện này?",
            buttons=[
                MDRectangleFlatButton(
                    text="Hủy",
                    on_release=lambda x: xoadialog.dismiss()
                ),
                MDRectangleFlatButton(
                    text="Xóa",
                    on_release=lambda x: (MyApp.get_running_app().DB.xoa_sukien(n), xoadialog.dismiss(), MyApp.get_running_app().root.get_screen('sukien').reload()),
                ),
            ],
        )
        xoadialog.open()

class MatrixGrid(MDGridLayout):
    header_row = ["", "T2", "T3", "T4", "T5", "T6", "T7", "CN"] 
    row_labels = ["K1", "K2", "K3", "K4", "K5"] 
    matrix_data = []

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.create_matrix()

    def create_matrix(self, *args):
        self.clear_widgets()
        self.matrix_data = MyApp.get_running_app().DB.lich_tuan()

        for title in self.header_row:
            self.add_widget(self.create_cell(title, is_header=True))

        for row_idx, row in enumerate(self.matrix_data):
            self.add_widget(self.create_cell(self.row_labels[row_idx], is_header=True))
            for cell in row:
                self.add_widget(self.create_cell(cell))

    def create_cell(self, value, is_header=False, size=50):
        """Tạo ô vuông có màu tùy thuộc vào giá trị và loại ô"""
        if is_header:
            color = (0.3, 0.3, 0.3, 0.9) 
            text_color = (1, 1, 1, 1)
        else:
            color = (0.2, 0.6, 1, 0.9) if value == 1 else (0.9, 0.9, 0.9, 0.9)
            text_color = (0, 0, 0, 1)  

        card = MDCard(
            size_hint=(1, None),
            height=dp(30),
            md_bg_color=color,
            radius=[5],
        )
        label = MDLabel(
            font_name='SignikaNegative-VariableFont_wght.ttf',
            text=str(value),
            halign="center",
            theme_text_color="Custom",
            text_color=text_color
        )
        if is_header: card.add_widget(label)
        return card

class CardItem(MDCard):
    def __init__(self, title, description, op = False, type=None, **kwargs):
        super().__init__(**kwargs)
        self.size_hint_y = None
        self.height = dp(80)
        self.padding = 10
        self.line_color = primary_color = (0.2, 0.6, 1, 0.9)
        
        box = MDBoxLayout(orientation="vertical", spacing=5, size_hint_x=0.7)

        title_label = MDLabel(
            text=title,
            size_hint_y=0.7,
            theme_text_color="Primary",
            bold=True,
            font_style='H6'
        )

        desc_label = MDLabel(
            font_name='SignikaNegative-VariableFont_wght.ttf',
            text=description,
            size_hint_y=0.7,
            theme_text_color="Secondary"
        )

        buttons = MDFloatLayout(size_hint_x=0.3)

        prop_button = MDFlatButton(
            text = "Chi tiết",
            pos_hint={'center_x': 0.5,'center_y': 0.8},
            on_release=lambda x: Chitiet_Screen.show(n=op),
        )
        del_button = MDFlatButton(
            text = "   Xóa  ",
            pos_hint={'center_x': 0.5,'center_y': 0.2},
            theme_text_color="Custom",
            text_color=(1, 0, 0, 0.7),
            on_release=lambda x: Chitiet_Screen.xoa(n=op),
        )

        buttonsk = MDFloatLayout(size_hint_x=0.3)

        prop_buttonsk = MDFlatButton(
            text = "Chi tiết",
            pos_hint={'center_x': 0.5,'center_y': 0.8},
            on_release=lambda x: Chitiet_Screen.showsk(n=op),
        )
        del_buttonsk = MDFlatButton(
            text = "   Xóa  ",
            pos_hint={'center_x': 0.5,'center_y': 0.2},
            theme_text_color="Custom",
            text_color=(1, 0, 0, 0.7),
            on_release=lambda x: Chitiet_Screen.xoask(n=op),
        )
        buttons.add_widget(prop_button)
        buttons.add_widget(del_button)
        
        buttonsk.add_widget(prop_buttonsk)
        buttonsk.add_widget(del_buttonsk)
        
        box.add_widget(title_label)
        box.add_widget(desc_label)
        self.add_widget(box)
        if op and type=='lop': self.add_widget(buttons)
        elif op and type=='sukien': self.add_widget(buttonsk)

class ListLich(MDBoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.scroll = ScrollView(do_scroll_y=True, bar_width=10)
        self.list_view = MDList()
        self.scroll.add_widget(self.list_view)
        self.add_widget(self.scroll)
        self.create_list()

    def create_list(self):
        self.list_view.clear_widgets()
        lst = MyApp.get_running_app().DB.lich_ngay()
        if len(lst) == 0:
            self.list_view.add_widget(MDLabel(
                font_name='SignikaNegative-VariableFont_wght.ttf',
                text="Không có sự kiện nào trong ngày hôm nay",
                halign="center",
                valign="bottom",
                size_hint_y=None,
                text_color=(0.2, 0.6, 1, 0.9)))
            return
        else:
            for i in lst: 
                card = CardItem(title=i[0], 
                                description=f'{i[1]} - {i[2]}  {i[3]}' if i[2] != '' else f'{i[1]} {i[3]}',)
                self.list_view.add_widget(card)
                self.list_view.add_widget(Widget(size_hint_y=None, height=dp(10))) 

class ListLop(MDBoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.scroll = ScrollView(do_scroll_y=True, bar_width=10)
        self.list_view = MDList()
        self.scroll.add_widget(self.list_view)
        self.add_widget(self.scroll)
        self.create_list()

    def create_list(self):
        self.list_view.clear_widgets()
        lst, lst2 = MyApp.get_running_app().DB.ds_lop()
        if len(lst) == 0 and len(lst2) == 0:
            self.list_view.add_widget(MDLabel(
                font_name='SignikaNegative-VariableFont_wght.ttf',
                text="Không có lớp học nào",
                halign="center",
                valign="bottom",
                size_hint_y=None,
                text_color=(0.2, 0.6, 1, 0.9)))
            return
        else: 
            if len(lst) == 0:
                self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Không có lớp học hiện tại",
                    halign="center",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
            else:
                self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Các lớp học hiện tại:",
                    halign="left",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
                for i in lst: 
                    card = CardItem(title=i[1], description=i[2] + ' > ' + i[3], op=i[0], type='lop')
                    self.list_view.add_widget(card)
                    self.list_view.add_widget(Widget(size_hint_y=None, height=dp(10))) 
            if len(lst2) == 0:
                self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Không có lớp học đã hoàn thành",
                    halign="center",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
            else:
                self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Các lớp học đã hoàn thành:",
                    halign="left",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
                for i in lst2: 
                    card = CardItem(title=i[1], description=i[2] + ' > ' + i[3], op=i[0], type='lop')
                    self.list_view.add_widget(card)
                    self.list_view.add_widget(Widget(size_hint_y=None, height=dp(10)))

class ListSuKien(MDBoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.scroll = ScrollView(do_scroll_y=True, bar_width=10)
        self.list_view = MDList()
        self.scroll.add_widget(self.list_view)
        self.add_widget(self.scroll)
        self.create_list()

    def create_list(self):
        self.list_view.clear_widgets()
        lst, lst2 = MyApp.get_running_app().DB.ds_sukien()
        if len(lst) == 0 and len(lst2) == 0:
            self.list_view.add_widget(MDLabel(
                font_name='SignikaNegative-VariableFont_wght.ttf',
                text="Không có sự kiện nào",
                halign="center",
                valign="bottom",
                size_hint_y=None,
                text_color=(0.2, 0.6, 1, 0.9)))
            return
        else: 
            self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Các sự kiện sắp diễn ra:",
                    halign="left",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
            if len(lst) == 0:
                self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Không có sự kiện sắp tới",
                    halign="center",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
            else:
                for i in lst: 
                    card = CardItem(title=i[1], 
                                    description=i[2] + ' ' + i[3] + ' ' + i[4]  + ('-' + i[5] if i[5] != '' else ''),
                                    op=i[0], type='sukien')
                    self.list_view.add_widget(card)
                    self.list_view.add_widget(Widget(size_hint_y=None, height=dp(10))) 
            if len(lst2) == 0:
                self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Không có sự kiện đã qua",
                    halign="center",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
            else:
                self.list_view.add_widget(MDLabel(
                    font_name='SignikaNegative-VariableFont_wght.ttf',
                    text="Các sự kiện đã kết thúc:",
                    halign="left",
                    valign="bottom",
                    size_hint_y=None,
                    text_color=(0.2, 0.6, 1, 0.9)))
                for i in lst2: 
                    card = CardItem(title=i[1], 
                                    description=i[2] + ' ' + i[3] + ' ' + i[4]  + ('-' + i[5] if i[5] != '' else ''),
                                    op=i[0], type='sukien')
                    self.list_view.add_widget(card)
                    self.list_view.add_widget(Widget(size_hint_y=None, height=dp(10)))

class ListTB(MDBoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.scroll = ScrollView(do_scroll_y=True, bar_width=10)
        self.list_view = MDList()
        self.scroll.add_widget(self.list_view)
        self.add_widget(self.scroll)
        self.create_list()

    def create_list(self):
        self.list_view.clear_widgets()
        lst = MyApp.get_running_app().DB.ds_thongbao(MyApp.get_running_app().nhatky)
        if len(lst) == 0:
            self.list_view.add_widget(MDLabel(
                font_name='SignikaNegative-VariableFont_wght.ttf',
                text="Không có thông báo nào",
                halign="center",
                valign="bottom",
                size_hint_y=None,
                text_color=(0.2, 0.6, 1, 0.9)))
            return
        else:
            for i in lst: 
                card = CardItem(title="Thông báo mới", description=i[1])
                self.list_view.add_widget(card)
                self.list_view.add_widget(Widget(size_hint_y=None, height=dp(10)))

class MyApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Light"
        self.Them = _ScreenManager.screen_them.Them(self)
        self.Them2 = _ScreenManager.screen_them2.Them2(self)
        self.Chitiet = _ScreenManager.screen_chitiet.Chitiet()
        self.DB = db_act.DB()
        self.DB.khoitao()
        threading.Thread(target=self.thongbao, daemon=True).start()
        return Builder.load_string(KV)
    
    def on_start(self):
        self.prevous_screen = None
        self.load_state()
    baotruoc = 30
    batthongbao = True
    nhatky = 30

    def thongbao(self):
        while self.batthongbao:
            now = datetime.now()
            if now.second == 0:
                print(f"[{now.strftime('%H:%M:%S')}] In ra đúng lúc 0s")
                s = datetime.strftime(datetime.now() + timedelta(minutes=self.baotruoc), '%Y%m%d%H%M')
                lst = self.DB.taothongbao(thoigian=s)
                for i in lst: 
                    Clock.schedule_once(lambda dt, msg=f"[b]Thông báo mới:\n"+i: self.thongbaonoi(msg))
                    time.sleep(5)
                time.sleep(60 - datetime.now().second)
            else:
                time.sleep(0.5)
    def thongbaonoi(self, message):
        current_screen = self.root.current_screen
        layout = MDFloatLayout()
        card = MDCard(
            orientation='vertical',
            size_hint=(0.9, None),
            height="80dp",
            pos_hint={"center_x": 0.5, "top": 0.95},
            line_color=MDApp.get_running_app().theme_cls.primary_color,
            radius=[12, 12, 12, 12],
            padding="12dp"
        )
        label = MDLabel(
            text=message,
            halign="left",
            valign="middle",
            theme_text_color="Primary",
            font_name='SignikaNegative-VariableFont_wght.ttf'
        )
        card.add_widget(label)
        layout.add_widget(card)
        current_screen.add_widget(layout)
        Clock.schedule_once(lambda dt: current_screen.remove_widget(layout), 4)
        
    def load_state(self):
        root = self.root.get_screen('thongtin')
        if os.path.exists('quanly_config.json'):
            with open('quanly_config.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
                batthongbao = root.ids.batthongbao.active = data.get('batthongbao', False)
                baotruoc = root.ids.baotruoc.text =         data.get('baotruoc', '')
                nhatky = root.ids.nhatky.text =             data.get('nhatky', '')
            if baotruoc != '': self.baotruoc = int(baotruoc)
            else: self.baotruoc = 30
            if nhatky != '': self.nhatky = int(nhatky)
            else: self.nhatky = 30
            if batthongbao: self.batthongbao = True
            else: self.batthongbao = False
    def save_state(self):
        root = self.root.get_screen('thongtin')
        data = {
            'batthongbao': root.ids.batthongbao.active,
            'baotruoc': root.ids.baotruoc.text if root.ids.baotruoc.text != '' else "30",
            'nhatky': root.ids.nhatky.text if root.ids.baotruoc.text != '' else "30"
        }
        with open('quanly_config.json', 'w', encoding='utf-8') as f:
            json.dump(data, f)
        self.load_state()

    def xoatoanbo(self):
        self.xoadialog = MDDialog(
            title="!!! Cảnh báo !!!",
            text="Bạn có chắc chắn muốn xóa toàn bộ dữ liệu hiện có?",
            buttons=[
                MDFlatButton(
                    text="Hủy",
                    theme_text_color="Primary",
                    on_release=lambda x: self.xoadialog.dismiss()
                ),
                MDFlatButton(
                    text="Xóa",
                    theme_text_color="Custom",
                    text_color=(1, 0, 0, 1),
                    on_release=lambda x: (self.xoadialog.dismiss(), self.cfm_xoatoanbo()),
                ),
            ],
        )
        self.xoadialog.open()       
    def cfm_xoatoanbo(self):
        os.remove('quanly.db')
        os.remove('quanly_config.json')
        self.restart_app()
    def restart_app(self):
        import subprocess
        import sys
        subprocess.Popen([sys.executable] + sys.argv)
        self.stop()

    def save_screen(self, screen = ''):
        self.prevous_screen = screen

MyApp().run()