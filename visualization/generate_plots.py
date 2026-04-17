import pandas as pd
import os
from plot_functions import (
    plot_response_time_trend,
    plot_response_time_distribution,
    plot_success_rate,
    plot_error_distribution,
    plot_hourly_requests
)

def main():
    # 获取脚本所在目录的父目录
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # 加载数据
    data_path = os.path.join(base_dir, 'data', 'api_test_data.csv')
    df = pd.read_csv(data_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # 生成图表
    print("生成响应时间趋势图...")
    plot_response_time_trend(df)
    
    print("生成响应时间分布图...")
    plot_response_time_distribution(df)
    
    print("生成成功率趋势图...")
    plot_success_rate(df)
    
    print("生成错误码分布图...")
    plot_error_distribution(df)
    
    print("生成每小时请求量图...")
    plot_hourly_requests(df)
    
    print("所有图表生成完成！")

if __name__ == "__main__":
    main()
