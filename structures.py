import pandas as pd
import re

class RegionMapping():
    SPECIAL = {
        'город москва столица российской федерации город федерального значения': 'г. Москва',
        'москва': 'г. Москва',
        'город санкт-петербург город федерального значения': 'г. Санкт-Петербург',
        'санкт-петербург': 'г. Санкт-Петербург',
        'город федерального значения севастополь': 'г. Севастополь',
    }

    DROP_REGIONS = [
        'федеральный округ', 'российская федерация', 'за пределами', 'гу мвд',
        'без ао', 'без а/о', 'без данных по', 'кроме ', 'ненецк', 'ханты'
    ]

    def normalize_regions(self, name):
        s = re.sub(r'\s+', ' ', str(name)).strip()
        low = s.lower()
        special = self.SPECIAL
        if low in special:
            return special[low]
        if any(k in low for k in self.DROP_REGIONS):
            return None
        s = re.sub(r'\s*\((до|с) .*?\)', '', s)
        s = re.sub(r'\s*\((Адыгея|Татарстан)\)', '', s)
        s = s.replace('Северная Осетия - Алания', 'Северная Осетия-Алания')
        s = s.replace('Кемеровская область - Кузбасс', 'Кемеровская область')
        s = s.replace('Еврейская АО', 'Еврейская автономная область')
        s = s.replace('Чукотский АО', 'Чукотский автономный округ')
        if s == 'Чувашская Республика':
            s = 'Чувашская Республика - Чувашия'
        return s.strip()

class MonthsMapping:
    MONTHS = {
        'январь': 'янв', 
        'февраль': 'фев', 
        'март': 'мар', 
        'апрель': 'апр', 
        'май': 'май', 
        'июнь': 'июн',
        'июль': 'июл', 
        'август': 'авг', 
        'сентябрь': 'сен', 
        'октябрь': 'окт', 
        'ноябрь': 'ноя', 
        'декабрь': 'дек'
    }

    MON = {
        'янв': 1, 
        'фев': 2, 
        'мар': 3, 
        'апр': 4, 
        'май': 5, 
        'июн': 6, 
        'июл': 7, 
        'авг': 8, 
        'сен': 9, 
        'окт': 10, 
        'ноя': 11, 
        'дек': 12
    }

    MON_BACK = {v: k for k, v in MON.items()}

    def short_month(self, col):
        parts = str(col).split()
        if len(parts) == 2 and parts[0] in self.MONTHS:
            return f'{self.MONTHS[parts[0]]} {parts[1]}'
        return col

    def to_date(self, c):
        if isinstance(c, str):
            m, y = c.split()
            return pd.Timestamp(int(y), self.MON[m], 1)
        return pd.Timestamp(c)

    def back(self, df):
        out = df.copy()
        out.columns = [f'{self.MON_BACK[d.month]} {d.year}' for d in out.columns]
        return out.reset_index()
