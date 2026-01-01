import sqlite3
from datetime import datetime, timedelta, date, time
class DB:

    def action(self, s, fetchall=False):
        conn = sqlite3.connect('quanly.db')
        c = conn.cursor()
        if type(s) != str:
            for i in s:
                c.execute(i)
        else: c.execute(s)
        if fetchall:
            return c.fetchall()
        conn.commit()
        conn.close()

    def khoitao(self):
        commands = [
            '''CREATE TABLE IF NOT EXISTS lop (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ten TEXT NOT NULL,
                ngay_bd TEXT NOT NULL,
                ngay_kt TEXT NOT NULL,
                ghichu TEXT
            )''',
            '''CREATE TABLE IF NOT EXISTS sukien (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ten TEXT NOT NULL,
                diadiem TEXT NOT NULL,
                ngay TEXT NOT NULL,
                gio_bd TEXT NOT NULL,
                gio_kt TEXT,
                thoigianchuan TEXT,
                ghichu TEXT, 
                thuoclop BOOLEAN NOT NULL
            )''',
            '''CREATE TABLE IF NOT EXISTS thongbao (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                noidung TEXT NOT NULL,
                ngaythang TEXT NOT NULL
            )'''
        ]
        DB.action(self, commands)

    def them_lop(self, ten, vitri, ngay_bd, ngay_kt, gio_bd, gio_kt, ghichu):
        lsten = [i[0] for i in DB.action(self, s="SELECT ten FROM lop",fetchall=True)]
        if ten not in lsten: DB.action(self, s=f"""INSERT INTO lop (ten, ngay_bd, ngay_kt, ghichu) 
                                       VALUES ('{ten}', '{ngay_bd.strftime('%d-%m-%Y')}', '{ngay_kt.strftime('%d-%m-%Y')}', '{ghichu}')""")
        else:
            lop = [i for i in DB.action(self, s=f"SELECT * FROM lop WHERE ten = '{ten}'", fetchall=True)[0]]
            bd = min(datetime.strptime(lop[2], '%d-%m-%Y').date(), ngay_bd)
            kt = max(datetime.strptime(lop[3], '%d-%m-%Y').date(), ngay_kt)
            DB.action(self, s=f"UPDATE lop SET ngay_bd = '{bd.strftime('%d-%m-%Y')}', ngay_kt = '{kt.strftime('%d-%m-%Y')}', ghichu = '{ghichu}' WHERE ten = '{ten}'")
        date_list = []
        current_date = ngay_bd
        while current_date <= ngay_kt:
            date_list.append(current_date)
            current_date += timedelta(days=7)
        for i in date_list:
            DB.action(self, s=f"""INSERT INTO sukien (ten, diadiem, ngay, gio_bd, gio_kt, thoigianchuan, ghichu, thuoclop) 
                      VALUES ('{ten}', '{vitri}',   '{i.strftime("%d-%m-%Y")}',    '{gio_bd.strftime("%H:%M")}', '{gio_kt.strftime("%H:%M") if gio_kt != '' else ''}', {i.strftime("%Y%m%d")    + gio_bd.strftime("%H%M")}, '{ghichu}', 1)""")

    def them_sukien(self, ten, diadiem, ngay, gio_bd, gio_kt, ghichu):
        DB.action(self, s=f"""INSERT INTO sukien (ten, diadiem, ngay, gio_bd, gio_kt, thoigianchuan, ghichu, thuoclop) 
                      VALUES ('{ten}', '{diadiem}', '{ngay.strftime('%d-%m-%Y')}', '{gio_bd.strftime("%H:%M")}', '{gio_kt.strftime("%H:%M") if gio_kt != '' else ''}', {ngay.strftime("%Y%m%d") + gio_bd.strftime("%H%M")}, '{ghichu}', 0)""")
    
    def lich_ngay(self):
        lst = DB.action(self, s=f"SELECT ten, gio_bd, gio_kt, diadiem FROM sukien WHERE ngay = '{datetime.now().strftime("%d-%m-%Y")}'", fetchall=True)
        return sorted(
            lst,
            key=lambda x: datetime.strptime(x[1], '%H:%M')
        )
    
    def lich_tuan(self):
        today = date.today()
        weekday = today.weekday() 
        monday = today - timedelta(days=weekday)
        week_dates = [(monday + timedelta(days=i)) for i in range(7)]
        lst = []
        for i in week_dates:
            lst.extend(DB.action(self, s=f"SELECT ten, gio_bd, gio_kt, ngay FROM sukien WHERE ngay = '{i.strftime('%d-%m-%Y')}' AND thuoclop = 1", fetchall=True))
        lst = [list(i) for i in lst]
        time_matrix = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0]]
        for i in lst:
            bd = datetime.strptime(i[1], "%H:%M").time()
            kt = datetime.strptime(i[2], "%H:%M").time()
            if time(7, 0)   <= bd <= time(8, 30):  time_matrix[0][datetime.strptime(i[3], '%d-%m-%Y').date().weekday()] = 1
            if time(10, 30) <= kt <= time(12, 0):  time_matrix[1][datetime.strptime(i[3], '%d-%m-%Y').date().weekday()] = 1
            if time(13, 0)  <= bd <= time(14, 30): time_matrix[2][datetime.strptime(i[3], '%d-%m-%Y').date().weekday()] = 1
            if time(16, 30) <= kt <= time(18, 0):  time_matrix[3][datetime.strptime(i[3], '%d-%m-%Y').date().weekday()] = 1
            if time(19, 30) <= kt <= time(21, 00): time_matrix[4][datetime.strptime(i[3], '%d-%m-%Y').date().weekday()] = 1
        return time_matrix
    
    def ds_lop(self):
        lstx = DB.action(self, s="SELECT id, ten, ngay_bd, ngay_kt FROM lop", fetchall=True)
        def lonhon(item):
            date = datetime.strptime(item[3], '%d-%m-%Y').date()
            return date >= datetime.now().date()
        def nhohon(item):
            date = datetime.strptime(item[3], '%d-%m-%Y').date()
            return date < datetime.now().date()
        return (sorted(list(filter(lonhon, lstx)), 
                       key=lambda x: (datetime.strptime(x[2], '%d-%m-%Y'), 
                                      datetime.strptime(x[3], '%d-%m-%Y'))), 
                sorted(list(filter(nhohon, lstx)), reverse=True,
                       key=lambda x: (datetime.strptime(x[2], '%d-%m-%Y'), 
                                      datetime.strptime(x[3], '%d-%m-%Y')))
               )
    
    def ds_sukien(self):
        lstx  = DB.action(self, s=f"SELECT id, ten, diadiem, ngay, gio_bd, gio_kt FROM sukien WHERE thuoclop = 0", fetchall=True)
        def lonhon(item):
            if item[5] != '': dt = datetime.strptime(f"{item[3]} {item[5]}", '%d-%m-%Y %H:%M')
            else: dt = datetime.strptime(f"{item[3]} {item[4]}", '%d-%m-%Y %H:%M')
            return dt >= datetime.now()
        def nhohon(item):
            if item[5] != '': dt = datetime.strptime(f"{item[3]} {item[5]}", '%d-%m-%Y %H:%M')
            else: dt = datetime.strptime(f"{item[3]} {item[4]}", '%d-%m-%Y %H:%M')
            return dt < datetime.now()
        return (sorted(list(filter(lonhon, lstx)), 
                       key=lambda x: (datetime.strptime(x[3], '%d-%m-%Y'), 
                                      datetime.strptime(x[4], '%H:%M'))), 
                sorted(list(filter(nhohon, lstx)), reverse=True,
                       key=lambda x: (datetime.strptime(x[3], '%d-%m-%Y'), 
                                      datetime.strptime(x[4], '%H:%M')))
               )
    
    def lay_bh_theo_ten(self, ten):
        lst = DB.action(self, s=f"SELECT ngay, gio_bd, gio_kt, diadiem FROM sukien WHERE thuoclop = 1 AND ten = '{ten}'", fetchall=True)
        return sorted(
            lst,
            key=lambda x: (datetime.strptime(x[0], '%d-%m-%Y'), 
                           datetime.strptime(x[1], '%H:%M'))
        )
    
    def chitiet_lop(self, id):
        lst = DB.action(self, s=f"SELECT ten, ngay_bd, ngay_kt, ghichu FROM lop WHERE id = {id}", fetchall=True)
        return lst
    
    def chitiet_sukien(self, id):
        lst = DB.action(self, s=f"SELECT ten, diadiem, ngay, gio_bd, gio_kt, ghichu FROM sukien WHERE id = {id}", fetchall=True)[0]
        return lst
    
    def xoa_lop(self, id):
        ten = DB.action(self, s=f"SELECT ten FROM lop WHERE id = {id}", fetchall=True)[0][0]
        DB.action(self, s=f"DELETE FROM lop WHERE id = {id}")
        DB.action(self, s=f"DELETE FROM sukien WHERE thuoclop = 1 AND ten = '{ten}'")
    
    def xoa_sukien(self, id):
        DB.action(self, s=f"DELETE FROM sukien WHERE id = {id}")

    def taothongbao(self, thoigian):
        res = []
        lst = DB.action(self, s=f"SELECT ten, ngay, gio_bd, diadiem, thuoclop FROM sukien WHERE thoigianchuan = '{thoigian}'", fetchall=True)
        for i in lst:
            noidung = ""
            if i[4] == 1: noidung += "Lớp học "
            else: noidung += "Sự kiện "
            noidung += f"{i[0]} sẽ diễn ra vào lúc {i[2]} ngày {i[1]}"
            if i[3] != '': noidung += f", tại {i[3]}"
            print(noidung)
            res.append(noidung)
            DB.action(self, s=f"INSERT INTO thongbao (noidung, ngaythang) VALUES ('{noidung}', '{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}')")
        return res

    def ds_thongbao(self, songay):
        lst = DB.action(self, s="SELECT * FROM thongbao", fetchall=True)
        def loc(item):
            dt = datetime.strptime(item[2], '%d-%m-%Y %H:%M:%S').date()
            return date.today() - timedelta(days=songay) < dt <= date.today()
            
        return sorted(list(filter(loc, lst)), reverse=True)
    