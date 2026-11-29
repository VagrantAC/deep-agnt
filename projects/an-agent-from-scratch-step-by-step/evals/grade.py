def parse_trace_line(line):
    try:
        num = line.split(']')[0][1:]
        return int(num), line[len(num)+3:]
    except:
        return None
