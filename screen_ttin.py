KV = '''

<Thongtin_Screen>:
    name: 'thongtin'
    MDFloatLayout:
        MDTopAppBar:
            title: 'Nhóm 04'
            pos_hint: {'top': 1}
        
        MDCard:
            size_hint: (0.9, 0.09)
            pos_hint: {'center_x': 0.5, 'center_y': 0.8}
            line_color: app.theme_cls.primary_color 
            padding: 10
            MDFloatLayout: 
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Bật thông báo'
                    pos_hint: {'center_x': 0.55, 'center_y': 0.5}
                MDSwitch:
                    id: batthongbao
                    pos_hint: {'center_x': 0.85, 'center_y': 0.32}
                    
                    
        MDCard:
            size_hint: (0.9, 0.09)
            pos_hint: {'center_x': 0.5, 'center_y': 0.7}
            line_color: app.theme_cls.primary_color 
            padding: 10
            MDFloatLayout: 
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Nhận thông báo trước:'
                    pos_hint: {'center_x': 0.55, 'center_y': 0.5}
                MDTextField:
                    id: baotruoc
                    halign: 'right'
                    size_hint_x: 0.15
                    pos_hint: {'center_x': 0.78, 'center_y': 0.5}
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'phút'
                    pos_hint: {'center_x': 1.37, 'center_y': 0.5}
        
        MDCard:
            size_hint: (0.9, 0.09)
            pos_hint: {'center_x': 0.5, 'center_y': 0.6}
            line_color: app.theme_cls.primary_color 
            padding: 10
            MDFloatLayout: 
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Ghi nhật ký thông báo trong:'
                    pos_hint: {'center_x': 0.55, 'center_y': 0.5}
                MDTextField:                    
                    id: nhatky
                    halign: 'right'
                    size_hint_x: 0.15
                    pos_hint: {'center_x': 0.78, 'center_y': 0.5}
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'ngày'
                    pos_hint: {'center_x': 1.37, 'center_y': 0.5}
                
        MDCard:
            size_hint: (0.9, 0.09)
            pos_hint: {'center_x': 0.5, 'center_y': 0.5}
            line_color: app.theme_cls.primary_color 
            padding: 10
            MDFloatLayout: 
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    text: 'Xóa tất cả dữ liệu'
                    theme_text_color: 'Custom'
                    text_color: (1, 0, 0, 1) 
                    pos_hint: {'center_x': 0.55, 'center_y': 0.5}
                MDFillRoundFlatButton:
                    text: 'Xóa'
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    size_hint: (0.07, 0.7)
                    pos_hint: {'center_x': 0.9, 'center_y': 0.5}
                    md_bg_color: 1, 0, 0, 1
                    text_color: 1, 1, 1, 1
                    on_release: app.xoatoanbo()

        MDFillRoundFlatButton:
            text: 'Áp dụng'
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            size_hint: (0.3, 0.05)
            pos_hint: {'center_x': 0.5, 'center_y': 0.4}
            on_release: app.save_state()

        MDLabel:
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            text: 'Phiên bản: 1.0.0'
            pos_hint: {'center_x': 0.85, 'center_y': 0.13}

        MDTopAppBar:
            pos_hint: {'center_y': 0.03}
            MDBoxLayout:
                orientation: 'horizontal'
                MDIconButton:
                    size_hint_x: 1
                    icon: 'calendar-check' 
                    on_release: 
                        root.manager.transition.direction = 'right'  
                        root.manager.current = 'lich'
                MDIconButton:
                    size_hint_x: 1
                    icon: 'account-details-outline'  
                    on_release: 
                        root.manager.transition.direction = 'right'  
                        root.manager.current = 'lop'  
                MDFloatingActionButton:
                    size_hint_x: 1
                    icon: 'hospital'
                    icon_size: '32sp'
                    md_bg_color: app.theme_cls.primary_color 
                    on_release: 
                        root.manager.current = 'them'
                        root.manager.transition.direction = 'up'
                        app.save_screen('thongtin')
                MDIconButton:
                    size_hint_x: 1
                    icon: 'message-alert-outline'
                    on_release: 
                        root.manager.transition.direction = 'right'  
                        root.manager.current = 'thongbao'  
                MDIconButton:
                    size_hint_x: 1
                    icon: 'menu' 
            MDBoxLayout:
                orientation: 'horizontal'
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    size_hint_x: 1
                    pos_hint: {'center_y': 1}
                    halign: 'center'
                    text: 'Lịch học'
                    font_size: '15sp'
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    size_hint_x: 1
                    pos_hint: {'center_y': 1}
                    halign: 'center'
                    text: 'Danh sách'
                    font_size: '15sp'
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    size_hint_x: 1
                    pos_hint: {'center_y': 1}
                    halign: 'center'
                    font_size: '15sp'
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    size_hint_x: 1
                    pos_hint: {'center_y': 1}
                    halign: 'center'
                    text: 'Thông báo'
                    font_size: '15sp'
                MDLabel:
                    font_name: 'SignikaNegative-VariableFont_wght.ttf'
                    size_hint_x: 1
                    pos_hint: {'center_y': 1}
                    halign: 'center'
                    text: 'Cài đặt'
                    font_size: '15sp'
'''
