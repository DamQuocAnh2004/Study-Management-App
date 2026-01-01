KV = '''

<Lop_Screen>:
    name: 'lop'
    MDFloatLayout:
        MDTopAppBar:
            title: 'Nhóm 04'
            pos_hint: {'top': 1}

        MDFillRoundFlatButton:
            pos_hint: {'center_x': 0.3, 'center_y': 0.85}
            size_hint_x: 0.5
            text: "Lịch học"

        MDRoundFlatButton:
            pos_hint: {'center_x': 0.7, 'center_y': 0.85}
            size_hint_x: 0.5
            text: "Sự kiện"
            on_release:
                root.manager.current = 'sukien'
                root.manager.transition.direction = 'left'

        ScrollView:
            pos_hint: {'center_y': 0.46}
            size_hint_y: 0.72
            ListLop:
                id: list_container
                
        MDTopAppBar: 
            pos_hint: {'center_y': 0.03}
            MDBoxLayout:
                orientation: 'horizontal'
                MDIconButton:
                    size_hint_x: 1
                    icon: 'calendar-check' 
                    on_release: 
                        root.manager.current = 'lich'
                        root.manager.transition.direction = 'right'  
                MDIconButton:
                    size_hint_x: 1
                    icon: 'account-details-outline'  
                MDFloatingActionButton:
                    size_hint_x: 1
                    icon: 'hospital'
                    icon_size: '32sp'
                    md_bg_color: app.theme_cls.primary_color 
                    on_release: 
                        root.manager.current = 'them'
                        root.manager.transition.direction = 'up'
                        app.save_screen('lop')
                MDIconButton:
                    size_hint_x: 1
                    icon: 'message-alert-outline'
                    on_release: 
                        root.manager.current = 'thongbao'  
                        root.manager.transition.direction = 'left'  
                MDIconButton:
                    size_hint_x: 1
                    icon: 'menu' 
                    on_release: 
                        root.manager.current = 'thongtin'  
                        root.manager.transition.direction = 'left'  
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