from kivymd.uix.dialog import MDDialog
from kivymd.uix.pickers import MDDatePicker, MDTimePicker
from kivymd.uix.filemanager import MDFileManager
from kivy.clock import Clock
import os
import db_act
import icalendar
KV = '''

<Them_Screen>:
    name: 'them'
    MDFloatLayout:
        MDIconButton:
            icon: 'arrow-left'
            pos_hint: {'top': 1}
            on_release:
                root.manager.current = app.prevous_screen
                root.manager.transition.direction = 'down'

        MDFillRoundFlatButton:
            pos_hint: {'center_x': 0.3, 'center_y': 0.915}
            size_hint_x: 0.5
            text: "Lịch học"

        MDRoundFlatButton:
            pos_hint: {'center_x': 0.7, 'center_y': 0.915}
            size_hint_x: 0.5
            text: "Sự kiện"
            on_release:
                root.manager.current = 'them2'
                root.manager.transition.direction = 'left'
        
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
                    text: 'Nhập tên lớp học:'

                MDTextField:
                    id: lop_lop
 
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Nhập vị trí lớp học:'

                MDTextField:
                    id: vitri_lop

                MDBoxLayout:
                    orientation: 'horizontal'
                    MDLabel:
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        text: 'Ngày bắt đầu:'
                    MDRoundFlatButton:
                        id: bd_lop
                        text: 'Chọn ngày'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        size_hint: (0.5, 0.7)
                        pos_hint: {'center_y': 0.5}
                        on_release: app.Them.pick_date(1)

                MDBoxLayout:
                    orientation: 'horizontal'
                    MDLabel:
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        text: 'Ngày kết thúc:'
                    MDRoundFlatButton:
                        id: kt_lop
                        text: 'Chọn ngày'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        size_hint: (0.5, 0.7)
                        pos_hint: {'center_y': 0.5}
                        on_release: app.Them.pick_date(2)
                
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
                        on_release: app.Them.picktime()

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
                        on_release: app.Them.picktimekt()

                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Ghi chú (nếu có):'

                MDTextField:
                    id: ghichu_lop

                MDWidget:

                MDFloatLayout:
                    MDFillRoundFlatButton:
                        pos_hint: {'center_x': 0.5, 'center_y': 0.5}
                        size_hint_x: 0.7
                        text: 'Đọc tệp .ICS'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        on_release: app.Them.open_file_manager()

                MDWidget:
                    
                MDFloatLayout:
                    MDFillRoundFlatButton:
                        pos_hint: {'center_x': 0.5, 'center_y': 0.5}
                        size_hint_x: 0.7
                        text: 'Thêm'
                        font_name: 'SignikaNegative-VariableFont_wght.ttf'
                        on_release: app.Them.themlop()
                MDWidget:
                    

'''

class Them:
    def __init__(self, app):
        self.app = app
        self.ngay_bd = ''
        self.ngay_kt = ''
        self.gio = ''
        self.gio_kt = ''
        self.file_manager = MDFileManager(
            exit_manager = self.exit_manager,
            select_path = self.select_path
        )
    
    def pick_date(self, date_num):
        date_dialog = MDDatePicker()
        date_dialog.bind(on_save = lambda instance, value, _: self.get_date(value, date_num), on_cancel = self.on_cancel)
        date_dialog.open() 
    def get_date(self, value, date_num):
        ngay = value.strftime("%d-%m-%Y")
        screen = self.app.root.get_screen('them')
        if date_num == 1:
            screen.ids.bd_lop.text = ngay
            self.ngay_bd = value
        else:  
            screen.ids.kt_lop.text = ngay
            self.ngay_kt = value

    def picktime(self):
        time_dialog = MDTimePicker()
        time_dialog.bind(on_save=self.gettime, on_cancel=self.on_cancel)
        time_dialog.open()
    def gettime(self, instance, value):
        self.gio = value
        screen = self.app.root.get_screen('them')
        screen.ids.gio.text=value.strftime("%H:%M")        
    def picktimekt(self):
        time_dialog = MDTimePicker()
        time_dialog.bind(on_save=self.gettimekt, on_cancel=self.on_cancel)
        time_dialog.open()
    def gettimekt(self, instance, value):
        self.gio_kt = value
        screen = self.app.root.get_screen('them')
        screen.ids.gio_kt.text=value.strftime("%H:%M")
    def on_cancel(self, instance, value):
        pass  

    def themlop(self):
        screen = self.app.root.get_screen('them')
        lop = screen.ids.lop_lop.text
        vitri = screen.ids.vitri_lop.text
        ghichu = screen.ids.ghichu_lop.text
        ngay_bd = self.ngay_bd
        ngay_kt = self.ngay_kt
        gio = self.gio
        gio_kt = self.gio_kt

        lopduocthem = [lop, vitri, ngay_bd, ngay_kt, gio, gio_kt, ghichu]
        if '' in (lop, vitri, ngay_bd, ngay_kt, gio, gio_kt): 
            chotrong = []
            if lop == '': chotrong.append('Tên lớp')
            if vitri == '': chotrong.append('Vị trí lớp')
            if ngay_bd == '': chotrong.append('Ngày bắt đầu lớp')
            if ngay_kt == '': chotrong.append('Ngày kết thúc lớp')
            if gio == '': chotrong.append('Giờ bắt đầu')
            if gio_kt == '': chotrong.append('Giờ kết thúc')
            thongbaotrong = ', '.join(chotrong) + ' không được để trống'
            self.dialog = MDDialog(text=thongbaotrong)
            self.dialog.open()
            Clock.schedule_once(lambda dt: self.dialog.dismiss(), 1.5)
        elif ngay_bd > ngay_kt:  
            self.dialog = MDDialog(text='Ngày bắt đầu không được lớn hơn ngày kết thúc')
            self.dialog.open()
            Clock.schedule_once(lambda dt: self.dialog.dismiss(), 1.5)
        elif gio > gio_kt:  
            self.dialog = MDDialog(text='Giờ bắt đầu không được lớn hơn giờ kết thúc')
            self.dialog.open()
            Clock.schedule_once(lambda dt: self.dialog.dismiss(), 1.5)
        else: 
            db_act.DB().them_lop(lop, vitri, ngay_bd, ngay_kt, gio, gio_kt, ghichu)
            self.dialog = MDDialog(text='ĐÃ LƯU LỚP HỌC')
            self.dialog.open()
            Clock.schedule_once(lambda dt: self.close_dialog(), 1.5)

    def close_dialog(self):
        self.dialog.dismiss() 
        self.reset()

    def reset(self):
        screen = self.app.root.get_screen('them')
        screen.ids.lop_lop.text = ''
        screen.ids.vitri_lop.text = ''
        screen.ids.ghichu_lop.text = ''
        self.ngay_bd = ''
        self.ngay_kt = ''
        self.gio = ''
        screen.ids.bd_lop.text = 'Chọn ngày'
        screen.ids.kt_lop.text = 'Chọn ngày'
        screen.ids.gio.text = 'Chọn giờ'
        screen.ids.gio_kt.text = 'Chọn giờ'

    def open_file_manager(self):
        start = os.getcwd()
        self.file_manager.show(start)
    def exit_manager(self):
        self.file_manager.close()
    def select_path(self, path):
        self.exit_manager()
        events = self.read_ics(path)
        for event in events:
            ten = str(event['summary'])
            vitri = str(event['location'])
            ngay_bd = event['start'].date()
            ngay_kt = event['end'].date()
            gio_bd = event['start'].time()
            gio_kt = event['end'].time()
            ghichu = str(event['description'])
            db_act.DB().them_lop(ten, vitri, ngay_bd, ngay_kt, gio_bd, gio_kt, ghichu)
        self.dialog = MDDialog(text='ĐÃ LƯU LỚP HỌC')
        self.dialog.open()
        Clock.schedule_once(lambda dt: self.close_dialog(), 1.5)

    def read_ics(self, file_path):
        with open(file_path, 'rb') as f:
            calendar = icalendar.Calendar.from_ical(f.read())
        events = []
        for component in calendar.walk():
            if component.name == "VEVENT":
                event = {
                    "summary": component.get("SUMMARY"),
                    "start": component.get("DTSTART").dt,
                    "end": component.get("DTEND").dt,
                    "location": component.get("LOCATION"),
                    "description": component.get("DESCRIPTION")
                }
                events.append(event)
        return events