import requests
import urllib
from urllib.parse import urlencode, unquote, quote_plus
from urllib.request import urlopen
import json
import pandas as pd
from tabulate import tabulate

pd.set_option('display.width', 5000)
pd.set_option('display.max_rows', 5000)
pd.set_option('display.max_columns', 5000)
pd.set_option('display.expand_frame_repr', False)
pd.set_option('display.colheader_justify', 'center')

# 기상청 일반 인증키 (Decoding Key)
Key = "2d4f8fb1d7ac3747310c452702150ef6467a9b78e983564f0959441b7d2f550e"

# ASOS 기본 URL
BasicUrl = "http://apis.data.go.kr/1360000/AsosHourlyInfoService/getWthrDataList"

# 부산 종관 번호
STN = "159"   # 부산

# 출력할 주요 컬럼
cols = ["tm", "stnId", "stnNm", "ta", "rn", "ws", "wd", "hm", "pa"]


def get_asos_data(start_dt, start_hh, end_dt, end_hh):
    params = '?' + urlencode({
        quote_plus("serviceKey"): Key,
        quote_plus("dataType"): "JSON",
        quote_plus("dataCd"): "ASOS",
        quote_plus("dateCd"): "HR",
        quote_plus("startDt"): start_dt,
        quote_plus("startHh"): start_hh,
        quote_plus("endDt"): end_dt,
        quote_plus("endHh"): end_hh,
        quote_plus("stnIds"): STN
    })

    FinalURL = BasicUrl + unquote(params)
    req = urllib.request.Request(FinalURL)
    response_body = urlopen(req).read()

    data = json.loads(response_body)

    try:
        DF = pd.DataFrame.from_dict(data['response']['body']['items']['item'])
    except:
        print("데이터가 없음:", start_dt, start_hh, "~", end_dt, end_hh)
        return None

    return DF


if __name__ == '__main__':

    # 1. 2024년 12월 04일 15시 ~ 18시
    df1 = get_asos_data("20241204", "15", "20241204", "18")
    if df1 is not None:
        df1.to_json("2024_12_04_15_18.json", force_ascii=False, indent=4)
        print("\n=== 2024-12-04 15~18시 ===")
        print(tabulate(df1[cols], headers="keys", tablefmt="psql", showindex=False))

    # 2. 2025년 06월 04일 12시 ~ 16시
    df2 = get_asos_data("20250604", "12", "20250604", "16")
    if df2 is not None:
        df2.to_json("2025_06_04_12_16.json", force_ascii=False, indent=4)
        print("\n=== 2025-06-04 12~16시 ===")
        print(tabulate(df2[cols], headers="keys", tablefmt="psql", showindex=False))

    # 3. 2025년 11월 15일 00시 ~ 03시
    df3 = get_asos_data("20251115", "00", "20251115", "03")
    if df3 is not None:
        df3.to_json("2025_11_15_00_03.json", force_ascii=False, indent=4)
        print("\n=== 2025-11-15 00~03시 ===")
        print(tabulate(df3[cols], headers="keys", tablefmt="psql", showindex=False))
