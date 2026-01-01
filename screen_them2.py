from kivymd.uix.dialog import MDDialog
from kivymd.uix.pickers import MDDatePicker, MDTimePicker
from kivy.clock import Clock
KV = '''

<Them2_Screen>:
    name: 'them2'
    MDFloatLayout:
        MDIconButton:
            icon: 'arrow-left'
            pos_hint: {'top': 1} 
            on_release:
                root.manager.current = app.prevous_screen
                root.manager.transition.direction = 'down'

        MDRoundFlatButton:
            pos_hint: {'center_x': 0.3, 'center_y': 0.915}
            size_hint_x: 0.5
            text: "Lịch học"
            on_release:
                root.manager.current = 'them'
                root.manager.transition.direction = 'right'

        MDFillRoundFlatButton:
            pos_hint: {'center_x': 0.7, 'center_y': 0.915}
            size_hint_x: 0.5
            text: "Sự kiện"

        MDCard:
            size_hint: (0.9, 0.85)
            pos_hint: {'center_x': 0.5, 'center_y': 0.45}
            line_color: app.theme_cls.primary_color 
            padding: 10

            MDBoxLayout:
                orientation: 'vertical'

                MDWidget:

                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Nhập tên sự kiện:'
                
                MDTextField:
                    id: sukien_sukien
                
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'      
                    text: 'Nhập địa điểm sự kiện (nếu có):'
                
                MDTextField:
                    id: diadiem_sukien

                MDBoxLayout:
                    orientation: 'horizontal'
                    MDLabel:
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        text: 'Ngày bắt đầu:'
                    MDRoundFlatButton:
                        id: ngay
                        text: 'Chọn ngày'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        size_hint: (0.5, 0.7)
                        pos_hint: {'center_y': 0.5}
                        on_release: app.Them2.pickdate()
                        
                MDBoxLayout:   
                    orientation: 'horizontal'
                    MDLabel:
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        text: 'Giờ bắt đầu:'  
                    MDRoundFlatButton:
                        id: gio
                        text: 'Chọn giờ'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        size_hint: (0.5, 0.7)
                        pos_hint: {'center_y': 0.5}
                        on_release: app.Them2.picktime()
                             
                MDBoxLayout:   
                    orientation: 'horizontal'
                    MDLabel:
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        text: 'Giờ kết thúc:'  
                    MDRoundFlatButton:
                        id: gio_kt
                        text: 'Chọn giờ'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        size_hint: (0.5, 0.7)
                        pos_hint: {'center_y': 0.5}
                        on_release: app.Them2.picktimekt()
                
                
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Ghi chú (nếu có):'
                MDTextField:
                    id: ghichu_sukien

                MDWidget:
                MDWidget:
                MDWidget:
                MDWidget:

                MDFloatLayout:
                    MDFillRoundFlatButton:
                        pos_hint: {'center_x': 0.5, 'center_y': 0.5}
                        size_hint_x: 0.7
                        text: 'Thêm'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        on_release: app.Them2.themsukien()

                MDWidget:
'''

class Them2:
    def __init__(self, app):
        self.app = app
        self.ngay = ''
        self.gio = ''
        self.gio_kt = ''

    def pickdate(self):
        date_dialog = MDDatePicker()
        date_dialog.bind(on_save=self.getdate, on_cancel=self.on_cancel)
        date_dialog.open()

    def getdate(self, instance, value, date_range):
        self.ngay = value
        screen = self.app.root.get_screen('them2')
        screen.ids.ngay.text=value.strftime("%d-%m-%Y")

    def picktime(self):
        time_dialog = MDTimePicker()
        time_dialog.bind(on_save=self.gettime, on_cancel=self.on_cancel)
        time_dialog.open()

    def gettime(self, instance, value):
        self.gio = value
        screen = self.app.root.get_screen('them2')
        screen.ids.gio.text=value.strftime("%H:%M")

    def picktimekt(self):
        time_dialog = MDTimePicker()
        time_dialog.bind(on_save=self.gettimekt, on_cancel=self.on_cancel)
        time_dialog.open()

    def gettimekt(self, instance, value):
        self.gio_kt = value
        screen = self.app.root.get_screen('them2')
        screen.ids.gio_kt.text=value.strftime("%H:%M")

    def on_cancel(self, instance, value):
        pass

    def themsukien(self):
        screen = self.app.root.get_screen('them2')
        sukien = screen.ids.sukien_sukien.text
        diadiem = screen.ids.diadiem_sukien.text
        ghichu = screen.ids.ghichu_sukien.text
        ngay = self.ngay
        gio = self.gio
        gio_kt = self.gio_kt
        
        sukienduocthem = [sukien, diadiem, ngay, gio, gio_kt, ghichu]
        if '' in (sukien, ngay, gio): 
            chotrong = []
            if sukien == '': chotrong.append('Tên sự kiện')
            if ngay == '': chotrong.append('Ngày diễn ra sự kiện')
            if gio == '': chotrong.append('Thời gian bắt đầu sự kiện')
            thongbaotrong = ', '.join(chotrong) + ' không được để trống'
            self.dialog = MDDialog(text=thongbaotrong)
            self.dialog.open()
            Clock.schedule_once(lambda dt: self.dialog.dismiss(), 1.5)
        else: 
            self.app.DB.them_sukien(sukien, diadiem, ngay, gio, gio_kt, ghichu)            
            self.dialog = MDDialog(text='ĐÃ LƯU SỰ KIỆN')
            self.dialog.open()
            Clock.schedule_once(lambda dt: self.close_dialog(), 1.5)

    def close_dialog(self):
        self.dialog.dismiss()
        self.reset()

    def reset(self):
        screen = self.app.root.get_screen('them2')
        screen.ids.sukien_sukien.text = ''
        screen.ids.diadiem_sukien.text = ''
        screen.ids.ghichu_sukien.text = ''
        self.ngay = ''
        self.gio = ''
        self.gio_kt = ''
        screen.ids.ngay.text = 'Chọn ngày'
        screen.ids.gio.text = 'Chọn giờ'
        screen.ids.gio_kt.text = 'Chọn giờ'