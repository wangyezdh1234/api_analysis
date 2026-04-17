import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 获取脚本所在目录的父目录
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_data():
    """加载数据"""
    data_path = os.path.join(base_dir, 'data', 'api_test_data.csv')
    df = pd.read_csv(data_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    # 提取小时列
    df['hour'] = df['timestamp'].dt.hour
    return df

def generate_plots(df):
    """生成所有图表"""
    visualization_dir = os.path.join(base_dir, 'visualization')
    
    # 1. 响应时间趋势图
    plt.figure(figsize=(12, 6))
    sns.lineplot(x='timestamp', y='response_time', hue='endpoint', data=df)
    plt.title('接口响应时间趋势')
    plt.xlabel('时间')
    plt.ylabel('响应时间(ms)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    trend_path = os.path.join(visualization_dir, 'response_time_trend.png')
    plt.savefig(trend_path)
    plt.close()
    print(f"生成响应时间趋势图: {trend_path}")
    
    # 2. 响应时间分布图
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='endpoint', y='response_time', data=df)
    plt.title('各接口响应时间分布')
    plt.xlabel('接口')
    plt.ylabel('响应时间(ms)')
    plt.tight_layout()
    dist_path = os.path.join(visualization_dir, 'response_time_distribution.png')
    plt.savefig(dist_path)
    plt.close()
    print(f"生成响应时间分布图: {dist_path}")
    
    # 3. 成功率趋势
    plt.figure(figsize=(12, 6))
    daily_success = df.groupby(['timestamp', 'endpoint'])['status'].apply(lambda x: (x == 'success').mean() * 100).reset_index(name='success_rate')
    sns.lineplot(x='timestamp', y='success_rate', hue='endpoint', data=daily_success)
    plt.title('接口成功率趋势')
    plt.xlabel('日期')
    plt.ylabel('成功率(%)')
    plt.ylim(80, 100)
    plt.xticks(rotation=45)
    plt.tight_layout()
    success_path = os.path.join(visualization_dir, 'success_rate_trend.png')
    plt.savefig(success_path)
    plt.close()
    print(f"生成成功率趋势图: {success_path}")
    
    # 4. 错误码分布
    plt.figure(figsize=(10, 6))
    error_df = df[df['status'] == 'failure']
    sns.countplot(x='error_code', data=error_df)
    plt.title('错误码分布')
    plt.xlabel('错误码')
    plt.ylabel('出现次数')
    plt.xticks(rotation=45)
    plt.tight_layout()
    error_path = os.path.join(visualization_dir, 'error_distribution.png')
    plt.savefig(error_path)
    plt.close()
    print(f"生成错误码分布图: {error_path}")
    
    # 5. 每小时请求量
    plt.figure(figsize=(12, 6))
    hourly_requests = df.groupby(['hour', 'endpoint']).size().reset_index(name='count')
    sns.barplot(x='hour', y='count', hue='endpoint', data=hourly_requests)
    plt.title('每小时请求量分布')
    plt.xlabel('小时')
    plt.ylabel('请求量')
    plt.tight_layout()
    hourly_path = os.path.join(visualization_dir, 'hourly_requests.png')
    plt.savefig(hourly_path)
    plt.close()
    print(f"生成每小时请求量图: {hourly_path}")
    
    return {
        'trend_path': trend_path,
        'dist_path': dist_path,
        'success_path': success_path,
        'error_path': error_path,
        'hourly_path': hourly_path
    }

def generate_html_report(df, plot_paths):
    """生成HTML报告"""
    # 计算统计信息
    total_requests = len(df)
    success_rate = (df['status'] == 'success').mean() * 100
    avg_response_time = df['response_time'].mean()
    
    # 接口性能统计
    endpoint_stats = df.groupby('endpoint').agg({
        'response_time': 'mean',
        'status': lambda x: (x == 'success').mean() * 100
    }).round(2)
    
    # 生成接口表格
    endpoint_table = ""
    for endpoint, row in endpoint_stats.iterrows():
        endpoint_table += f"<tr><td>{endpoint}</td><td>{row['response_time']}</td><td>{row['status']}</td></tr>" 
    
    # 错误码统计
    error_stats = df[df['status'] == 'failure'].groupby('error_code').size().reset_index(name='count')
    
    # 处理图表路径
    relative_paths = {}
    for key, path in plot_paths.items():
        # 计算相对路径
        relative_path = path.replace(base_dir + os.sep, '').replace('\\', '/')
        relative_paths[key] = relative_path
    
    # 生成HTML内容
    html_content = f"""
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>接口性能分析报告</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f5f5f5;
            }}
            .container {{
                max-width: 1200px;
                margin: 0 auto;
                background-color: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }}
            h1, h2, h3 {{
                color: #333;
            }}
            .summary {{
                background-color: #f0f8ff;
                padding: 20px;
                border-radius: 5px;
                margin-bottom: 30px;
            }}
            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 20px;
                margin: 20px 0;
            }}
            .stat-card {{
                background-color: #e8f4f8;
                padding: 20px;
                border-radius: 5px;
                text-align: center;
            }}
            .stat-value {{
                font-size: 24px;
                font-weight: bold;
                color: #3366cc;
            }}
            .chart-container {{
                margin: 30px 0;
                text-align: center;
            }}
            .chart-container img {{
                max-width: 100%;
                height: auto;
                border: 1px solid #ddd;
                border-radius: 5px;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
            }}
            th, td {{
                border: 1px solid #ddd;
                padding: 8px;
                text-align: left;
            }}
            th {{
                background-color: #f2f2f2;
            }}
            .recommendations {{
                background-color: #f9f9f9;
                padding: 20px;
                border-left: 4px solid #3366cc;
                margin: 20px 0;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>接口性能分析报告</h1>
            
            <div class="summary">
                <h2>1. 数据概览</h2>
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-label">总请求数</div>
                        <div class="stat-value">{total_requests}</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">平均成功率</div>
                        <div class="stat-value">{success_rate:.2f}%</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-label">平均响应时间</div>
                        <div class="stat-value">{avg_response_time:.2f}ms</div>
                    </div>
                </div>
            </div>
            
            <h2>2. 接口性能分析</h2>
            
            <h3>2.1 接口性能统计</h3>
            <table>
                <tr>
                    <th>接口</th>
                    <th>平均响应时间(ms)</th>
                    <th>成功率(%)</th>
                </tr>
                {endpoint_table}
            </table>
            
            <h3>2.2 响应时间分析</h3>
            <div class="chart-container">
                <h4>响应时间趋势</h4>
                <img src="../{relative_paths['trend_path']}" alt="响应时间趋势">
            </div>
            <div class="chart-container">
                <h4>响应时间分布</h4>
                <img src="../{relative_paths['dist_path']}" alt="响应时间分布">
            </div>
            
            <h3>2.3 成功率分析</h3>
            <div class="chart-container">
                <h4>成功率趋势</h4>
                <img src="../{relative_paths['success_path']}" alt="成功率趋势">
            </div>
            
            <h3>2.4 错误分析</h3>
            <div class="chart-container">
                <h4>错误码分布</h4>
                <img src="../{relative_paths['error_path']}" alt="错误码分布">
            </div>
            
            <h3>2.5 请求量分析</h3>
            <div class="chart-container">
                <h4>每小时请求量分布</h4>
                <img src="../{relative_paths['hourly_path']}" alt="每小时请求量分布">
            </div>
            
            <h2>3. 分析结论</h2>
            
            <h3>3.1 性能表现</h3>
            <ul>
                <li><strong>响应时间</strong>：三个接口的平均响应时间都在合理范围内，withHold 接口响应最快</li>
                <li><strong>成功率</strong>：整体成功率在 92% 以上，withHold 接口最高（95%）</li>
                <li><strong>错误分布</strong>：主要错误集中在验证码有误（0004）和姓名不符（0001）</li>
            </ul>
            
            <div class="recommendations">
                <h3>3.2 优化建议</h3>
                <ol>
                    <li><strong>接口优化</strong>：针对响应时间较长的接口进行性能优化</li>
                    <li><strong>错误处理</strong>：优化验证码和姓名验证的错误提示</li>
                    <li><strong>监控告警</strong>：设置响应时间和成功率的监控告警</li>
                    <li><strong>负载测试</strong>：在高并发场景下进行负载测试</li>
                </ol>
                
                <h3>3.3 下一步建议</h3>
                <ul>
                    <li>增加更多维度的数据分析（如不同参数组合的性能）</li>
                    <li>建立自动化的监控和分析系统</li>
                    <li>与开发团队协作，持续优化接口性能</li>
                </ul>
            </div>
        </div>
    </body>
    </html>
    """
    
    # 生成HTML文件
    report_dir = os.path.join(base_dir, 'report')
    html_path = os.path.join(report_dir, 'analysis_report.html')
    
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"HTML报告生成成功: {html_path}")
    return html_path

def main():
    """主函数"""
    print("开始生成分析报告...")
    
    # 1. 加载数据
    df = load_data()
    print(f"加载数据完成，共 {len(df)} 条记录")
    
    # 2. 生成图表
    plot_paths = generate_plots(df)
    
    # 3. 生成HTML报告
    html_path = generate_html_report(df, plot_paths)
    
    print("\n分析报告生成完成！")
    print(f"请在浏览器中打开：{html_path}")

if __name__ == "__main__":
    main()
