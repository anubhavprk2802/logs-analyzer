from pathlib import Path

def read_log_lines(file_path: Path | str):
    with open(file_path, "r") as file:
        for line in file:
            yield line.rstrip('\n')

def parse_line(log_raw_line: str)-> dict | None:
    parse_line_dict: dict = {}
    separated_list: list = log_raw_line.split(' | ')
    if len(separated_list) < 3:
        return None
    parse_line_dict["timestamp"] = separated_list[0]
    parse_line_dict["level"] = separated_list[1].upper()
    parse_line_dict["message"] = separated_list[2]
    if len(separated_list) > 3:
        parse_line_dict["meta"] = ' | '.join(separated_list[3:])
    return parse_line_dict

def analyze_logs(file_path: Path | str) -> tuple[dict[str,int],dict[str,int]]:
    invalid_count: int = 0
    total_count: int = 0
    unknown_level_count: int = 0
    error_message_counts: dict[str,int] = {}
    level_count: dict[str,int] = {'INFO':0,'WARNING':0,'ERROR':0}
    log_file = read_log_lines(file_path)
    for log in log_file:
        total_count += 1
        parse = parse_line(log)
        if parse is None:
            invalid_count += 1
        else:
            level: str = parse['level']
            try:
                level_count[level] += 1
                if level == "ERROR":
                    msg: str = parse['message']
                    error_message_counts[msg] = error_message_counts.get(msg, 0) + 1
            except KeyError:
                unknown_level_count += 1
    analyzed_dict = {
        "Total lines" : total_count,
        "INFO" : level_count['INFO'],
        "WARNING": level_count['WARNING'],
        "ERROR": level_count['ERROR'],
        "Invalid": invalid_count,
        "Unknow_level_count": unknown_level_count,
    }
    return analyzed_dict, error_message_counts

def print_report(analysis: dict, top_errors: dict, top_num:int):
    if analysis.get("Total lines",0) == 0:
        print("No log lines found")
    else:
        valid_lines = analysis.get('Total lines',0) - analysis.get('Invalid',0)
        if valid_lines > 0:
            error_rate: float | str = analysis.get("ERROR",0)/valid_lines
            error_rate = error_rate * 100
        else:
            error_rate = "N/A (no valid lines)"
        if len(top_errors) == 0:
            top_error: str = "None"
        else:
            top_items = sorted(top_errors.items(), key=lambda x: x[1], reverse=True)[:top_num]
            top_error: str = "\n".join(
                f"{i}) {msg} — {count}"
                for i, (msg, count) in enumerate(top_items, start=1)
            )
        print(f"Total lines:{analysis.get('Total lines',0)}"
              f"\nValid lines:{analysis.get('Total lines',0) - analysis.get('Invalid',0)}"
              f"\nInvalid lines:{analysis.get('Invalid',0)}"
              f"\nINFO:{analysis.get('INFO',0)}"
              f"\nWARNING:{analysis.get('WARNING',0)}"
              f"\nERROR:{analysis.get('ERROR',0)}"
              f"\nError rate:{error_rate:.2f}%" if isinstance(error_rate, float) else f"\nError rate:{error_rate}"
              f"\nTop errors:\n{top_error}")
