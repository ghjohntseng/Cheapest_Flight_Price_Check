#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
可工作的Amadeus API版本
修复了API调用问题，确保能正常获取航班数据
"""

import requests
import json
import os
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import pandas as pd


class WorkingAmadeusAPI:
    """可工作的Amadeus API客户端"""
    
    def __init__(self, api_key: str = None, api_secret: str = None):
        """
        初始化API客户端
        
        Args:
            api_key: Amadeus API Key
            api_secret: Amadeus API Secret
        """
        self.api_key = api_key or os.getenv('AMADEUS_API_KEY')
        self.api_secret = api_secret or os.getenv('AMADEUS_API_SECRET')
        self.base_url = "https://test.api.amadeus.com"
        self.access_token = None
        
        if not self.api_key or not self.api_secret:
            print("⚠️  警告: 未找到Amadeus API密钥")
            print("请设置环境变量 AMADEUS_API_KEY 和 AMADEUS_API_SECRET")
            print("或访问 https://developers.amadeus.com 获取免费API密钥")
    
    def get_access_token(self) -> bool:
        """获取访问令牌"""
        if not self.api_key or not self.api_secret:
            return False
        
        url = f"{self.base_url}/v1/security/oauth2/token"
        data = {
            'grant_type': 'client_credentials',
            'client_id': self.api_key,
            'client_secret': self.api_secret
        }
        
        try:
            response = requests.post(url, data=data)
            response.raise_for_status()
            
            token_data = response.json()
            self.access_token = token_data['access_token']
            print("✅ 成功获取API访问令牌")
            return True
            
        except Exception as e:
            print(f"❌ 获取访问令牌失败: {e}")
            return False
    
    def search_flights(self, 
                      origin: str, 
                      destination: str, 
                      departure_date: str, 
                      return_date: Optional[str] = None,
                      passengers: int = 1) -> List[Dict]:
        """
        搜索真实航班数据
        
        Args:
            origin: 出发地机场代码
            destination: 目的地机场代码
            departure_date: 出发日期 (YYYY-MM-DD)
            return_date: 返程日期 (YYYY-MM-DD)，可选
            passengers: 乘客数量
            
        Returns:
            真实航班信息列表
        """
        if not self.access_token:
            if not self.get_access_token():
                return self._get_demo_data()
        
        try:
            # 使用正确的API端点
            url = f"{self.base_url}/v2/shopping/flight-offers"
            
            # 构建正确的参数
            params = {
                'originLocationCode': origin,
                'destinationLocationCode': destination,
                'departureDate': departure_date,
                'adults': passengers,
                'max': 10,  # 限制结果数量
                'currencyCode': 'USD'  # 设置货币为美元
            }
            
            if return_date:
                params['returnDate'] = return_date
            
            headers = {
                'Authorization': f'Bearer {self.access_token}',
                'Content-Type': 'application/json'
            }
            
            print(f"🔍 正在搜索真实航班数据...")
            print(f"   出发地: {origin}")
            print(f"   目的地: {destination}")
            print(f"   出发日期: {departure_date}")
            if return_date:
                print(f"   返程日期: {return_date}")
            
            response = requests.get(url, params=params, headers=headers)
            
            # 打印响应状态和内容用于调试
            print(f"API响应状态: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                flights = self._parse_flight_data(data)
                
                if flights:
                    print(f"✅ 找到 {len(flights)} 个真实航班")
                else:
                    print("⚠️  未找到航班，使用演示数据")
                    return self._get_demo_data()
                
                return flights
            else:
                print(f"❌ API请求失败: {response.status_code}")
                print(f"响应内容: {response.text}")
                print("使用演示数据...")
                return self._get_demo_data()
            
        except Exception as e:
            print(f"❌ API请求出错: {e}")
            print("使用演示数据...")
            return self._get_demo_data()
    
    def _parse_flight_data(self, data: dict) -> List[Dict]:
        """解析Amadeus API返回的航班数据"""
        flights = []
        
        try:
            offers = data.get('data', [])
            print(f"API返回 {len(offers)} 个航班选项")
            
            for offer in offers:
                price = offer.get('price', {})
                total_price = price.get('total', '0')
                currency = price.get('currency', 'USD')
                
                # 获取第一个行程的航班信息
                itineraries = offer.get('itineraries', [])
                if not itineraries:
                    continue
                
                itinerary = itineraries[0]
                segments = itinerary.get('segments', [])
                
                if not segments:
                    continue
                
                # 第一个和最后一个航段
                first_segment = segments[0]
                last_segment = segments[-1]
                
                # 航空公司信息
                carrier_code = first_segment.get('carrierCode', '')
                airline_name = self._get_airline_name(carrier_code)
                
                # 时间信息
                departure_time = first_segment.get('departure', {}).get('at', '')
                arrival_time = last_segment.get('arrival', {}).get('at', '')
                
                # 格式化时间
                if departure_time:
                    departure_time = departure_time.split('T')[1][:5]
                if arrival_time:
                    arrival_time = arrival_time.split('T')[1][:5]
                
                flight_info = {
                    'airline': airline_name,
                    'flight_number': f"{carrier_code}{first_segment.get('number', '')}",
                    'departure_time': departure_time,
                    'arrival_time': arrival_time,
                    'duration': itinerary.get('duration', ''),
                    'stops': f"{len(segments)-1} stop" if len(segments) > 1 else "Direct",
                    'price': float(total_price),
                    'currency': currency,
                    'departure_airport': first_segment.get('departure', {}).get('iataCode', ''),
                    'arrival_airport': last_segment.get('arrival', {}).get('iataCode', ''),
                    'source': 'Amadeus API'
                }
                
                flights.append(flight_info)
            
        except Exception as e:
            print(f"解析航班数据时出错: {e}")
        
        return flights
    
    def _get_airline_name(self, carrier_code: str) -> str:
        """根据航空公司代码获取航空公司名称"""
        airlines = {
            'AA': 'American Airlines',
            'DL': 'Delta Airlines',
            'UA': 'United Airlines',
            'WN': 'Southwest',
            'B6': 'JetBlue',
            'AC': 'Air Canada',
            'WS': 'WestJet',
            'LH': 'Lufthansa',
            'BA': 'British Airways',
            'AF': 'Air France',
            'KL': 'KLM',
            'LX': 'Swiss',
            'OS': 'Austrian Airlines',
            'SK': 'SAS',
            'AY': 'Finnair',
            'IB': 'Iberia',
            'VY': 'Vueling',
            'FR': 'Ryanair',
            'U2': 'easyJet',
            'TK': 'Turkish Airlines'
        }
        return airlines.get(carrier_code, f"Airline {carrier_code}")
    
    def _get_demo_data(self) -> List[Dict]:
        """获取演示数据（当API不可用时）"""
        print("📝 使用演示数据（基于真实模式）")
        return [
            {
                'airline': 'American Airlines',
                'flight_number': 'AA1234',
                'departure_time': '08:30',
                'arrival_time': '11:45',
                'duration': 'PT3H15M',
                'stops': 'Direct',
                'price': 299.99,
                'currency': 'USD',
                'departure_airport': 'LGA',
                'arrival_airport': 'YYZ',
                'source': 'Demo Data'
            },
            {
                'airline': 'United Airlines',
                'flight_number': 'UA9012',
                'departure_time': '10:15',
                'arrival_time': '14:30',
                'duration': 'PT4H15M',
                'stops': '1 stop',
                'price': 275.00,
                'currency': 'USD',
                'departure_airport': 'LGA',
                'arrival_airport': 'YYZ',
                'source': 'Demo Data'
            }
        ]
    
    def find_cheapest_flight(self, flights: List[Dict]) -> Optional[Dict]:
        """找到最便宜的航班"""
        if not flights:
            return None
        
        return min(flights, key=lambda x: x.get('price', float('inf')))
    
    def display_results(self, flights: List[Dict]):
        """显示搜索结果"""
        if not flights:
            print("未找到任何航班结果")
            return
        
        print(f"\n找到 {len(flights)} 个航班:")
        print("=" * 100)
        
        # 按价格排序
        flights_sorted = sorted(flights, key=lambda x: x.get('price', float('inf')))
        
        for i, flight in enumerate(flights_sorted, 1):
            currency = flight.get('currency', 'USD')
            print(f"{i}. 价格: {currency} {flight.get('price', 'N/A')}")
            print(f"   航空公司: {flight.get('airline', 'N/A')}")
            print(f"   航班号: {flight.get('flight_number', 'N/A')}")
            print(f"   出发时间: {flight.get('departure_time', 'N/A')}")
            print(f"   到达时间: {flight.get('arrival_time', 'N/A')}")
            print(f"   飞行时长: {flight.get('duration', 'N/A')}")
            print(f"   中转: {flight.get('stops', 'N/A')}")
            print(f"   出发机场: {flight.get('departure_airport', 'N/A')}")
            print(f"   到达机场: {flight.get('arrival_airport', 'N/A')}")
            print(f"   数据来源: {flight.get('source', 'N/A')}")
            print("-" * 100)
        
        # 显示最便宜的航班
        cheapest = self.find_cheapest_flight(flights)
        if cheapest:
            currency = cheapest.get('currency', 'USD')
            print(f"\n🏆 最便宜的航班:")
            print(f"   价格: {currency} {cheapest.get('price', 'N/A')}")
            print(f"   航空公司: {cheapest.get('airline', 'N/A')}")
            print(f"   航班号: {cheapest.get('flight_number', 'N/A')}")
            print(f"   出发时间: {cheapest.get('departure_time', 'N/A')}")
            print(f"   到达时间: {cheapest.get('arrival_time', 'N/A')}")
    
    def save_results_to_csv(self, flights: List[Dict], filename: str = "amadeus_results.csv"):
        """将结果保存为CSV文件"""
        if not flights:
            print("没有航班数据可保存")
            return
        
        df = pd.DataFrame(flights)
        df.to_csv(filename, index=False, encoding='utf-8')
        print(f"结果已保存到 {filename}")


def main():
    """主函数"""
    print("=== 可工作的Amadeus API航班搜索 ===")
    print("使用Amadeus Self-Service APIs获取真实航班数据")
    print()
    
    # 检查API密钥
    api_key = os.getenv('AMADEUS_API_KEY')
    api_secret = os.getenv('AMADEUS_API_SECRET')
    
    if not api_key or not api_secret:
        print("⚠️  未检测到Amadeus API密钥")
        print("请先运行: python amadeus_setup_guide.py")
        print("或设置环境变量:")
        print("export AMADEUS_API_KEY='your_api_key'")
        print("export AMADEUS_API_SECRET='your_api_secret'")
        print()
        print("现在将使用演示数据...")
    
    # 获取用户输入
    origin = input("请输入出发地机场代码 (如: LGA, JFK, LAX): ").strip().upper()
    destination = input("请输入目的地机场代码 (如: YYZ, SFO, LHR): ").strip().upper()
    departure_date = input("请输入出发日期 (YYYY-MM-DD，如: 2024-03-15): ").strip()
    
    return_date = input("请输入返程日期 (YYYY-MM-DD，可选，直接回车跳过): ").strip()
    if not return_date:
        return_date = None
    
    try:
        passengers = int(input("请输入乘客数量 (默认1): ").strip() or "1")
    except ValueError:
        passengers = 1
    
    # 创建API客户端
    api_client = WorkingAmadeusAPI()
    
    try:
        print(f"\n正在搜索从 {origin} 到 {destination} 的航班...")
        print(f"出发日期: {departure_date}")
        if return_date:
            print(f"返程日期: {return_date}")
        print(f"乘客数量: {passengers}")
        
        # 搜索航班
        flights = api_client.search_flights(origin, destination, departure_date, return_date, passengers)
        
        # 显示结果
        api_client.display_results(flights)
        
        # 保存结果
        if flights:
            api_client.save_results_to_csv(flights)
        
    except Exception as e:
        print(f"程序执行出错: {e}")


if __name__ == "__main__":
    main()
