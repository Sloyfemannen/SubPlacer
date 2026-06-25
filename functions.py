import srt
import os

def testsrt(fil):
    tag = fil.split(".")[-1]
    if tag == "srt":
        return True
    else:
        return False

def displacefile(text, timeoffset, forward):
    if forward == True:
        for sub in text:
            sub.start += srt.srt_timestamp_to_timedelta(timeoffset)
            sub.end += srt.srt_timestamp_to_timedelta(timeoffset)
        return text
    elif forward == False:
        for sub in text:
            sub.start -= srt.srt_timestamp_to_timedelta(timeoffset)
            sub.end -= srt.srt_timestamp_to_timedelta(timeoffset)
        return text

def addtag(file):
    tag = "_displaced"
    name, ext = os.path.splitext(file)
    return name + tag + ext