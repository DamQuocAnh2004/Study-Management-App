KV = '''

<Thongbao_Screen>:
    name: 'thongbao'
    MDFloatLayout:
        MDTopAppBar:
            title: 'Nhóm 04'
            pos_hint: {'top': 1}

        ScrollView:
            pos_hint: {'center_y': 0.5}
            size_hint_y: 0.78
            ListTB:
                id: list_container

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
                        app.save_screen('thongbao')
                MDIconButton:
                    size_hint_x: 1
                    icon: 'message-alert-outline'
                MDIconButton:
                    size_hint_x: 1
                    icon: 'menu' 
                    on_release: 
                        root.manager.transition.direction = 'left'  
                        root.manager.current = 'thongtin'  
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