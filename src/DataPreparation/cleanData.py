
import re

def updateMovieName(df):
    for index,name in enumerate(df['Movie Name']):
        text = name.strip()
        text = re.sub("^\\d+\\.","",text)
        text = text.strip()
        df.loc[index,'Movie Name'] = text

def updateDurationToMin(df):
    for index,duration in enumerate(df['Duration']):
        if(type(duration) == int ):
            break
        hr = re.findall("^(\\d)",duration)
        hrInMin = int(hr[0])*60
        minu = re.findall("(\\d+)m",duration)
        try:
            minu = minu[0]
        except IndexError:
            minu = '0'
        totalMin = hrInMin + int(minu)
        df.loc[index,"Duration"] = str(totalMin)
    df['Duration'] = df['Duration'].astype(int)

def updateLikes(df):
    for index,like in enumerate(df['Likes']):
        if(type(like) == int):
            break
        like = re.findall("(\\d+(?:\\.\\d+)?)",like)
        like = float(like[0])*1000
        df.loc[index,'Likes'] = str(int(like))
    df['Likes'] = df['Likes'].astype(int)