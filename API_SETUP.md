# 真实航班API设置指南

## 🚀 获取Amadeus API密钥

### 步骤1: 注册账户
1. 访问 [Amadeus开发者网站](https://developers.amadeus.com)
2. 点击 "Sign Up" 注册免费账户
3. 验证邮箱地址

### 步骤2: 创建应用
1. 登录后进入 "My Self-Service Workspace"
2. 点击 "Create New App"
3. 填写应用信息：
   - App Name: Flight Price Checker
   - Description: 机票价格查询工具
   - Category: Travel
4. 选择 "Self-Service" 计划（免费）

### 步骤3: 获取API密钥
1. 创建应用后，你会看到：
   - **API Key** (Client ID)
   - **API Secret** (Client Secret)
2. 复制这两个值

## 🔧 配置API密钥

### 方法1: 环境变量（推荐）
```bash
# 在终端中设置
export AMADEUS_API_KEY="your_api_key_here"
export AMADEUS_API_SECRET="your_api_secret_here"

# 永久保存到 ~/.zshrc 或 ~/.bashrc
echo 'export AMADEUS_API_KEY="your_api_key_here"' >> ~/.zshrc
echo 'export AMADEUS_API_SECRET="your_api_secret_here"' >> ~/.zshrc
source ~/.zshrc
```

### 方法2: 创建 .env 文件
在项目根目录创建 `.env` 文件：
```
AMADEUS_API_KEY=your_api_key_here
AMADEUS_API_SECRET=your_api_secret_here
```

### 方法3: 直接在代码中设置
修改 `real_flight_api.py` 文件：
```python
api_client = RealFlightAPI(
    api_key="your_api_key_here",
    api_secret="your_api_secret_here"
)
```

## 📊 API限制

### 免费计划限制
- **每月请求数**: 2,000次
- **每秒请求数**: 10次
- **数据范围**: 全球航班数据
- **数据新鲜度**: 实时数据

### 付费计划
- **Self-Service Plus**: $99/月，50,000次请求
- **Enterprise**: 定制价格，无限请求

## 🧪 测试API连接

运行测试脚本：
```bash
python real_flight_api.py
```

如果配置正确，你会看到：
```
✅ 成功获取API访问令牌
🔍 正在搜索真实航班数据...
✅ 找到 X 个真实航班
```

## 🔍 支持的机场代码

### 美国主要机场
- **LGA** - 纽约拉瓜迪亚机场
- **JFK** - 纽约肯尼迪机场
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

## 🛠️ 故障排除

### 常见问题

1. **"未找到Amadeus API密钥"**
   - 检查环境变量是否正确设置
   - 确认API密钥格式正确

2. **"获取访问令牌失败"**
   - 验证API密钥和Secret是否正确
   - 检查网络连接

3. **"API请求失败"**
   - 检查是否超出请求限制
   - 验证机场代码是否正确

4. **"未找到航班"**
   - 尝试不同的日期
   - 检查机场代码是否存在
   - 某些航线可能没有直飞航班

### 获取帮助
- [Amadeus API文档](https://developers.amadeus.com/self-service)
- [API支持论坛](https://developers.amadeus.com/support)
- [GitHub Issues](https://github.com/amadeus4dev/amadeus-python)

## 📝 使用示例

```bash
# 设置API密钥
export AMADEUS_API_KEY="your_key"
export AMADEUS_API_SECRET="your_secret"

# 运行程序
python real_flight_api.py

# 输入示例：
# 出发地: LGA
# 目的地: YYZ
# 出发日期: 2024-03-15
# 返程日期: 2024-03-22
# 乘客数量: 1
```

## ⚠️ 重要提醒

1. **保护API密钥**: 不要将API密钥提交到公共代码仓库
2. **遵守使用条款**: 确保遵守Amadeus的使用条款
3. **合理使用**: 避免超出免费限制
4. **数据准确性**: API数据是实时的，但价格可能随时变化
