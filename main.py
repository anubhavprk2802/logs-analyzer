import log_analyzer as la
import log_analyzer_cli as lac

TOP_NUM_ERROR = 3 # Defaulted to 3 but can be changed to get top errors

def main()-> None:
    file_path: str = lac.get_target_path_from_cli()
    analysis, top_errors = la.analyze_logs(file_path=file_path)
    la.print_report(analysis, top_errors, top_num=TOP_NUM_ERROR)

if __name__ == "__main__":
    main()