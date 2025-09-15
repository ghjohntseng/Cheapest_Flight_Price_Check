# 机票价格查询工具

一个使用Amadeus Self-Service APIs获取实时航班价格信息的Python工具。支持全球航班搜索，自动找到最便宜的航班选项。

## ✨ 功能特点

- 🔍 **实时航班搜索** - 使用Amadeus官方API获取真实数据
- 💰 **美元价格显示** - 所有价格以美元(USD)显示
- 🏆 **自动价格比较** - 自动找到最便宜的航班
- 📊 **详细航班信息** - 航空公司、时间、价格、中转等
- 💾 **数据导出** - 自动保存为CSV文件
- 🌐 **全球覆盖** - 支持全球主要机场
- 👥 **多乘客支持** - 支持1-9名乘客搜索

## 📁 项目文件

- `working_amadeus_api.py` - 主要程序文件（推荐使用）
- `requirements.txt` - 项目依赖包
- `API_SETUP.md` - Amadeus API设置详细指南
- `amadeus_results.csv` - 搜索结果CSV文件（运行后生成）

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 获取Amadeus API密钥

1. 访问 [Amadeus开发者网站](https://developers.amadeus.com)
2. 注册免费账户
3. 创建新应用，选择"Self-Service"计划（免费）
4. 获取API Key和API Secret

### 3. 设置API密钥

```bash
# 方法1: 环境变量
export AMADEUS_API_KEY='your_api_key_here'
export AMADEUS_API_SECRET='your_api_secret_here'

# 方法2: 创建.env文件
echo "AMADEUS_API_KEY=your_api_key_here" > .env
echo "AMADEUS_API_SECRET=your_api_secret_here" >> .env
```

### 4. 运行程序

```bash
python working_amadeus_api.py
```

## 📖 使用示例

```
=== 可工作的Amadeus API航班搜索 ===
使用Amadeus Self-Service APIs获取真实航班数据

请输入出发地机场代码 (如: LGA, JFK, LAX): LGA
请输入目的地机场代码 (如: YYZ, SFO, LHR): YYZ
请输入出发日期 (YYYY-MM-DD，如: 2024-03-15): 2025-10-01
请输入返程日期 (YYYY-MM-DD，可选，直接回车跳过): 2025-10-20
请输入乘客数量 (默认1): 1

🔍 正在搜索真实航班数据...
   出发地: LGA
   目的地: YYZ
   出发日期: 2025-10-01
   返程日期: 2025-10-20
✅ 找到 10 个真实航班

🏆 最便宜的航班:
   价格: USD 343.31
   航空公司: Air Canada
   航班号: AC701
   出发时间: 06:00
   到达时间: 07:35
```

## 🌍 支持的机场代码

### 美国主要机场
- **LGA** - 纽约拉瓜迪亚机场
- **JFK** - 纽约肯尼迪机场
- **EWR** - 纽约纽瓦克机场
- **LAX** - 洛杉矶国际机场
- **SFO** - 旧金山国际机场
- **ORD** - 芝加哥奥黑尔机场
- **DFW** - 达拉斯沃思堡机场

### 国际主要机场
- **YYZ** - 多伦多皮尔逊机场
- **LHR** - 伦敦希思罗机场
- **CDG** - 巴黎戴高乐机场
- **FRA** - 法兰克福机场
- **NRT** - 东京成田机场
- **ICN** - 首尔仁川机场

## 💰 免费计划限制

- **每月请求数**: 2,000次
- **每秒请求数**: 10次
- **数据范围**: 全球航班数据
- **数据新鲜度**: 实时数据

对于个人使用完全足够！

## 🔧 故障排除

### 常见问题

1. **"未找到Amadeus API密钥"**
   ```bash
   # 检查环境变量
   echo $AMADEUS_API_KEY
   echo $AMADEUS_API_SECRET
   ```

2. **"获取访问令牌失败"**
   - 验证API密钥和Secret是否正确
   - 检查网络连接
   - 确认账户状态正常

3. **"未找到航班"**
   - 检查机场代码是否正确
   - 尝试不同的日期
   - 某些航线可能没有直飞航班

4. **价格显示为欧元**
   - 程序已设置为显示美元
   - 如果仍显示欧元，请检查API响应

### 获取帮助

- [Amadeus API文档](https://developers.amadeus.com/self-service)
- [API支持论坛](https://developers.amadeus.com/support)
- [GitHub Issues](https://github.com/amadeus4dev/amadeus-python)

## 📊 输出示例

程序会生成以下输出：

1. **控制台显示** - 航班列表和价格比较
2. **CSV文件** - `amadeus_results.csv` 包含所有航班详细信息

### CSV文件格式

```csv
airline,flight_number,departure_time,arrival_time,duration,stops,price,currency,departure_airport,arrival_airport,source
Air Canada,AC701,06:00,07:35,PT1H35M,Direct,343.31,USD,LGA,YYZ,Amadeus API
```

## 🛠️ 技术栈

- **Python 3.7+**
- **Amadeus Self-Service APIs** - 航班数据
- **Requests** - HTTP请求
- **Pandas** - 数据处理
- **BeautifulSoup4** - HTML解析（备用）

## 📝 许可证

MIT License - 详见LICENSE文件

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📞 支持

如果你遇到任何问题，请：

1. 查看故障排除部分
2. 检查Amadeus API文档
3. 提交GitHub Issue

---

**享受你的航班搜索体验！** ✈️