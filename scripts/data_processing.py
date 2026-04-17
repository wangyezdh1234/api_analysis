import pandas as pd
import os

def load_and_process_data():
    # 获取脚本所在目录的父目录
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # 加载数据
    data_path = os.path.join(base_dir, 'data', 'api_test_data.csv')
    df = pd.read_csv(data_path)
    
    # 转换时间戳
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # 提取日期和小时
    df['date'] = df['timestamp'].dt.date
    df['hour'] = df['timestamp'].dt.hour
    
    # 计算每天的请求数
    daily_requests = df.groupby('date').size().reset_index(name='request_count')
    daily_path = os.path.join(base_dir, 'data', 'daily_requests.csv')
    daily_requests.to_csv(daily_path, index=False)
    
    # 计算每个接口的平均响应时间
    avg_response_time = df.groupby('endpoint')['response_time'].mean().reset_index()
    avg_path = os.path.join(base_dir, 'data', 'avg_response_time.csv')
    avg_response_time.to_csv(avg_path, index=False)
    
    # 计算错误码分布
    error_distribution = df[df['status'] == 'failure'].groupby('error_code').size().reset_index(name='count')
    error_path = os.path.join(base_dir, 'data', 'error_distribution.csv')
    error_distribution.to_csv(error_path, index=False)
    
    print("数据处理完成")
    return df

if __name__ == "__main__":
    load_and_process_data()
