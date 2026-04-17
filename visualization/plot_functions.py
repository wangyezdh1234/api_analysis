import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 获取脚本所在目录的父目录
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

def plot_response_time_trend(df):
    """绘制响应时间趋势"""
    plt.figure(figsize=(12, 6))
    sns.lineplot(x='timestamp', y='response_time', hue='endpoint', data=df)
    plt.title('接口响应时间趋势')
    plt.xlabel('时间')
    plt.ylabel('响应时间(ms)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_path = os.path.join(base_dir, 'visualization', 'response_time_trend.png')
    plt.savefig(save_path)
    print(f"图表保存到: {save_path}")
    plt.show()

def plot_response_time_distribution(df):
    """绘制响应时间分布"""
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='endpoint', y='response_time', data=df)
    plt.title('各接口响应时间分布')
    plt.xlabel('接口')
    plt.ylabel('响应时间(ms)')
    plt.tight_layout()
    save_path = os.path.join(base_dir, 'visualization', 'response_time_distribution.png')
    plt.savefig(save_path)
    print(f"图表保存到: {save_path}")
    plt.show()

def plot_success_rate(df):
    """绘制成功率"""
    # 计算每天每个接口的成功率
    daily_success = df.groupby(['date', 'endpoint']).apply(
        lambda x: (x['status'] == 'success').mean() * 100
    ).reset_index(name='success_rate')
    
    plt.figure(figsize=(12, 6))
    sns.lineplot(x='date', y='success_rate', hue='endpoint', data=daily_success)
    plt.title('接口成功率趋势')
    plt.xlabel('日期')
    plt.ylabel('成功率(%)')
    plt.ylim(80, 100)
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_path = os.path.join(base_dir, 'visualization', 'success_rate_trend.png')
    plt.savefig(save_path)
    print(f"图表保存到: {save_path}")
    plt.show()

def plot_error_distribution(df):
    """绘制错误码分布"""
    error_df = df[df['status'] == 'failure']
    error_dist = error_df.groupby(['endpoint', 'error_code']).size().reset_index(name='count')
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x='error_code', y='count', hue='endpoint', data=error_dist)
    plt.title('错误码分布')
    plt.xlabel('错误码')
    plt.ylabel('出现次数')
    plt.xticks(rotation=45)
    plt.tight_layout()
    save_path = os.path.join(base_dir, 'visualization', 'error_distribution.png')
    plt.savefig(save_path)
    print(f"图表保存到: {save_path}")
    plt.show()

def plot_hourly_requests(df):
    """绘制每小时请求量"""
    hourly_requests = df.groupby(['hour', 'endpoint']).size().reset_index(name='count')
    
    plt.figure(figsize=(12, 6))
    sns.barplot(x='hour', y='count', hue='endpoint', data=hourly_requests)
    plt.title('每小时请求量分布')
    plt.xlabel('小时')
    plt.ylabel('请求量')
    plt.tight_layout()
    save_path = os.path.join(base_dir, 'visualization', 'hourly_requests.png')
    plt.savefig(save_path)
    print(f"图表保存到: {save_path}")
    plt.show()
