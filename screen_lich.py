KV = '''

<Lich_Screen>:
    name: 'lich'

    MDFloatLayout:
        MDTopAppBar:
            title: 'Nhóm 04'
            pos_hint: {'top': 1}
        MatrixGrid:    
            pos: (0, Window.height - self.height - dp(115))  
            id: matrix_grid
            cols: 8 
            padding: dp(10)
            spacing: dp(5)
            size_hint_y: None
            height: self.minimum_height
            width: self.minimum_width
        ScrollView:
            size_hint: (1, None)
            size: Window.width, matrix_grid.y - dp(70)
            pos: 0, matrix_grid.y - self.height
            ListLich:
                id: list_container
        MDLabel:
            font_name: 'SignikaNegative-VariableFont_wght.ttf'
            text: 'Hôm nay bạn thế nào?'
            pos: 0, matrix_grid.y + matrix_grid.height - dp(20)
            size_hint: (1, None)
            halign: 'center'
            bold: True
            font_size: '30sp'

        MDTopAppBar:
            pos_hint: {'center_y': 0.03}
            MDBoxLayout:
                orientation: 'horizontal'
                MDIconButton:
                    size_hint_x: 1
                    icon: 'calendar-check' 
                MDIconButton:
                    size_hint_x: 1
                    icon: 'account-details-outline'  
                    on_release: 
                        root.manager.current = 'lop' 
                        root.manager.transition.direction = 'left'                       
                MDFloatingActionButton:
                    size_hint_x: 1
                    icon: 'hospital'
                    icon_size: '32sp'
                    md_bg_color: app.theme_cls.primary_color 
                    on_release: 
                        root.manager.current = 'them'
                        root.manager.transition.direction = 'up'
                        app.save_screen('lich')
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