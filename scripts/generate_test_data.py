import pandas as pd
import numpy as np
import pytz
from datetime import datetime, timedelta

# 生成测试数据
def generate_test_data():
    # 接口列表
    endpoints = ['/Smsverification', '/agreementSign', '/withHold']
    
    # 错误码映射
    error_codes = {
        '/Smsverification': ['0000', '0004'],  # 成功/验证码有误
        '/agreementSign': ['0000', '0001', '0002', '0003', '4000'],  # 成功/姓名不符/商户号错误/时间戳有误/解密失败
        '/withHold': ['0000', '0005']  # 成功/扣款失败
    }
    
    # 生成时间序列
    start_time = datetime.now() - timedelta(days=7)
    timestamps = pd.date_range(start=start_time, periods=1000, freq='10min')

    
    data = []
    for ts in timestamps:
        endpoint = np.random.choice(endpoints)
        response_time = np.random.normal(150, 30)  # 均值150ms，标准差30ms
        response_time = max(50, min(500, response_time))  # 限制在50-500ms之间
        
        # 模拟成功率
        success_prob = 0.95 if endpoint == '/withHold' else 0.92
        status = 'success' if np.random.random() < success_prob else 'failure'
        
        if status == 'success':
            error_code = '0000'
        else:
            error_code = np.random.choice(error_codes[endpoint])
        
        # 模拟请求参数
        if endpoint == '/Smsverification':
            params = f"verifyCode={np.random.choice(['123456', '111111', '222222'])}"
        elif endpoint == '/agreementSign':
            params = f"userName={np.random.choice(['zhangsan', 'lisi', 'wangwu'])}"
        else:
            params = f"amount={np.random.randint(100, 10000)}"
        
        data.append({
            'timestamp': ts,
            'endpoint': endpoint,
            'response_time': round(response_time, 2),
            'status': status,
            'error_code': error_code,
            'request_params': params
        })
    
    # 保存数据
    df = pd.DataFrame(data)
    import os
    # 获取脚本所在目录的父目录
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, 'data', 'api_test_data.csv')
    df.to_csv(data_path, index=False)
    print(f"生成了 {len(df)} 条测试数据")
    print(f"数据保存到: {data_path}")

if __name__ == "__main__":
    generate_test_data()
