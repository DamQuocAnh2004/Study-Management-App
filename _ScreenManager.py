import screen_hello, screen_lich, screen_lop, screen_tbao, screen_ttin, screen_them, screen_them2, screen_sukien, screen_chitiet

KV = """
MDScreenManager:
    id: screen_manager
    transition:
    Hello_Screen:
    Lich_Screen:
    Lop_Screen:
    Sukien_Screen:
    Thongbao_Screen: 
    Thongtin_Screen:
    Them_Screen:
    Them2_Screen: 
    Chitiet_Screen:                

<transition> 
    transition:  MDSlideTransition(duration=0.5)    
""" + screen_hello.KV + screen_lich.KV + screen_lop.KV + screen_sukien.KV + screen_tbao.KV + screen_ttin.KV + screen_them.KV + screen_them2.KV + screen_chitiet.KV

print(KV)