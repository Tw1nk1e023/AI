#!/usr/bin/env python3
"""
智能天气分析系统 - 交互式版本
运行后直接显示结果，无需命令行参数
"""

import json
import random
import textwrap
from datetime import datetime, timedelta
import time


def clear_screen():
    """清屏函数"""
    print("\n" * 50)


def print_header(title):
    """打印标题"""
    print("=" * 70)
    print(f"✨ {title} ✨")
    print("=" * 70)


def print_menu(options):
    """打印菜单"""
    print("\n📋 请选择操作：")
    for i, (key, description) in enumerate(options.items(), 1):
        print(f"  {i}. {description}")
    print(f"  0. 退出程序")


def get_user_choice(options):
    """获取用户选择"""
    while True:
        try:
            choice = input("\n👉 请输入您的选择 (0-{}): ".format(len(options)))
            if choice == '0':
                return 'exit'
            elif choice.isdigit() and 1 <= int(choice) <= len(options):
                return list(options.keys())[int(choice) - 1]
            else:
                print("⚠️  请输入有效的选项编号！")
        except KeyboardInterrupt:
            print("\n\n👋 感谢使用，再见！")
            exit()


def get_weather_emoji(weather_text):
    """获取天气表情符号"""
    emoji_map = {
        '晴': '☀️', '多云': '⛅', '阴': '☁️',
        '小雨': '🌧️', '中雨': '🌧️', '大雨': '🌧️',
        '暴雨': '⛈️', '雷阵雨': '⛈️',
        '雪': '❄️', '雾': '🌫️', '霾': '😷'
    }
    return emoji_map.get(weather_text, '🌡️')


def generate_mock_weather(city_name, days=3):
    """生成模拟天气数据"""
    # 使用城市名称作为随机种子
    seed_value = sum(ord(c) for c in city_name) + days
    random.seed(seed_value)

    weather_types = ['晴', '多云', '阴', '小雨', '中雨', '大雨', '雷阵雨']
    wind_directions = ['东北风', '东南风', '西南风', '西北风']
    wind_scales = ['1-2级', '2-3级', '3-4级']

    forecast_days = []
    base_date = datetime.now()

    for i in range(days):
        forecast_date = base_date + timedelta(days=i)

        # 模拟季节变化
        month = forecast_date.month
        if month in [12, 1, 2]:  # 冬季
            base_temp = random.uniform(-5, 15)
        elif month in [6, 7, 8]:  # 夏季
            base_temp = random.uniform(20, 35)
        else:  # 春秋
            base_temp = random.uniform(10, 25)

        # 温度范围
        temp_min = round(base_temp - random.uniform(3, 8), 1)
        temp_max = round(base_temp + random.uniform(3, 8), 1)
        temp_avg = round((temp_min + temp_max) / 2, 1)

        # 天气类型
        weather = random.choice(weather_types)
        weather_emoji = get_weather_emoji(weather)

        # 其他参数
        humidity = random.randint(30, 90)
        if '雨' in weather:
            humidity = random.randint(60, 95)

        precip = 0
        if '雨' in weather:
            if '小' in weather:
                precip = round(random.uniform(0.1, 10), 1)
            elif '中' in weather:
                precip = round(random.uniform(10, 25), 1)
            else:
                precip = round(random.uniform(25, 50), 1)

        # 空气质量
        aqi = random.randint(20, 150)
        if aqi <= 50:
            aqi_level = "优 🟢"
        elif aqi <= 100:
            aqi_level = "良 🟡"
        elif aqi <= 150:
            aqi_level = "轻度污染 🟠"
        else:
            aqi_level = "中度污染 🔴"

        day_data = {
            'date': forecast_date.strftime('%Y-%m-%d'),
            'weekday': get_chinese_weekday(forecast_date),
            'weather': weather,
            'emoji': weather_emoji,
            'temp_min': temp_min,
            'temp_max': temp_max,
            'temp_avg': temp_avg,
            'wind_direction': random.choice(wind_directions),
            'wind_scale': random.choice(wind_scales),
            'humidity': humidity,
            'precipitation': precip,
            'uv_index': random.randint(0, 10),
            'aqi': aqi,
            'aqi_level': aqi_level,
            'sunrise': f"{random.randint(5, 7):02d}:{random.randint(0, 59):02d}",
            'sunset': f"{random.randint(17, 19):02d}:{random.randint(0, 59):02d}"
        }
        forecast_days.append(day_data)

    return {
        'city': city_name,
        'forecast_days': forecast_days,
        'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'data_source': '智能模拟系统'
    }


def get_chinese_weekday(date):
    """获取中文星期"""
    weekdays = ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日']
    return weekdays[date.weekday()]


def generate_ai_analysis(weather_data):
    """生成AI分析"""
    city = weather_data['city']
    forecast_days = weather_data['forecast_days']
    days = len(forecast_days)

    # 分析温度趋势
    temps = [day['temp_avg'] for day in forecast_days]
    avg_temp = sum(temps) / days

    # 分析主要天气
    weather_counts = {}
    for day in forecast_days:
        weather = day['weather']
        weather_counts[weather] = weather_counts.get(weather, 0) + 1

    main_weather = max(weather_counts.items(), key=lambda x: x[1])[0]

    # 分析降水
    has_rain = any('雨' in day['weather'] for day in forecast_days)
    total_precip = sum(day['precipitation'] for day in forecast_days)

    # 分析空气质量
    avg_aqi = sum(day['aqi'] for day in forecast_days) / days

    # 生成分析结果
    summary = f"{city}未来{days}天以{main_weather}为主，平均气温{avg_temp:.1f}°C。"
    if has_rain:
        summary += f"期间有降水，总雨量约{total_precip:.1f}mm。"

    # 健康建议
    if avg_temp < 10:
        health_advice = "❄️ 气温偏低，请注意防寒保暖，预防呼吸道疾病。建议穿着羽绒服、厚毛衣等保暖衣物，特别注意老人和儿童的保暖。"
    elif avg_temp > 28:
        health_advice = "🔥 气温偏高，注意防暑降温。建议穿着透气吸汗的衣物，多补充水分，避免在正午时分长时间户外活动。"
    else:
        health_advice = "🌤️ 气温适宜，是进行户外活动的好时机。建议穿着薄外套，注意早晚温差。"

    # 出行建议
    travel_tips = []
    if has_rain:
        travel_tips.append("🌧️ 有降水天气，建议携带雨具，选择公共交通工具出行。")
    if any('雷' in day['weather'] for day in forecast_days):
        travel_tips.append("⚡ 有雷雨天气，请注意防雷安全，避免在空旷地带活动。")
    if any(day['uv_index'] > 5 for day in forecast_days):
        travel_tips.append("☀️ 紫外线较强，建议使用防晒霜，佩戴太阳镜和遮阳帽。")

    travel_tips_text = "\n".join(travel_tips) if travel_tips else "天气条件适宜出行，建议合理安排行程。"

    # 衣着建议
    if avg_temp < 5:
        clothing = "🧥 冬季着装：羽绒服、厚棉服、保暖内衣、毛衣、围巾、手套、保暖鞋。"
    elif avg_temp < 15:
        clothing = "🧣 春秋着装：风衣、夹克、薄毛衣、长裤，可搭配围巾。"
    elif avg_temp < 25:
        clothing = "👔 春秋轻便装：衬衫、薄外套、长裤或裙子，早晚可加薄外套。"
    else:
        clothing = "👕 夏季着装：短袖T恤、短裤、裙子，选择透气吸汗面料。"

    # 活动推荐
    if has_rain:
        activity = "🏠 室内活动：逛博物馆、看电影、室内健身、图书馆阅读、咖啡厅小聚。"
    elif avg_temp > 25 and avg_temp < 30:
        activity = "🌳 户外活动：公园散步、郊游野餐、骑行、爬山、户外摄影。"
    elif avg_temp < 10:
        activity = "🏢 室内运动：健身房锻炼、游泳馆游泳、瑜伽、室内球类运动。"
    else:
        activity = "🚶‍♂️ 建议活动：根据天气情况安排适宜的户外或室内活动。"

    return {
        'summary': summary,
        'health_advice': health_advice,
        'travel_tips': travel_tips_text,
        'clothing_suggestion': clothing,
        'activity_recommendation': activity,
        'air_quality_advice': f"平均空气质量指数(AQI)为{avg_aqi:.0f}，属于{get_aqi_level(avg_aqi)}。",
        'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }


def get_aqi_level(aqi):
    """获取空气质量等级"""
    if aqi <= 50:
        return "优"
    elif aqi <= 100:
        return "良"
    elif aqi <= 150:
        return "轻度污染"
    elif aqi <= 200:
        return "中度污染"
    else:
        return "重度污染"


def print_weather_forecast(weather_data):
    """打印天气预报"""
    print_header(f"{weather_data['city']} 天气预报")
    print(f"📊 数据生成时间: {weather_data['generated_at']}")
    print(f"📡 数据来源: {weather_data['data_source']}")
    print("-" * 70)

    forecast_days = weather_data['forecast_days']

    for i, day in enumerate(forecast_days, 1):
        print(f"\n📅 第{i}天: {day['date']} {day['weekday']}")
        print("-" * 40)

        print(f"  天气: {day['emoji']} {day['weather']}")
        print(f"  温度: {day['temp_min']}°C ~ {day['temp_max']}°C (平均: {day['temp_avg']}°C)")
        print(f"  风力: {day['wind_direction']} {day['wind_scale']}")
        print(f"  湿度: {day['humidity']}%")

        if day['precipitation'] > 0:
            rain_level = "小雨" if day['precipitation'] < 10 else "中雨" if day['precipitation'] < 25 else "大雨"
            print(f"  降水: {day['precipitation']}mm ({rain_level})")

        uv_level = "弱" if day['uv_index'] <= 2 else "中等" if day['uv_index'] <= 5 else "强" if day[
                                                                                                     'uv_index'] <= 7 else "很强"
        print(f"  紫外线: {day['uv_index']}级 ({uv_level})")

        print(f"  空气质量: AQI {day['aqi']} ({day['aqi_level']})")
        print(f"  日出/日落: {day['sunrise']} / {day['sunset']}")


def print_ai_analysis(analysis_result):
    """打印AI分析结果"""
    print_header("🤖 AI智能分析报告")

    sections = [
        ("📋 天气趋势总结", analysis_result['summary']),
        ("💪 健康建议", analysis_result['health_advice']),
        ("🚗 出行建议", analysis_result['travel_tips']),
        ("👕 衣着建议", analysis_result['clothing_suggestion']),
        ("🎯 活动推荐", analysis_result['activity_recommendation']),
        ("🌬️ 空气质量提示", analysis_result['air_quality_advice'])
    ]

    for title, content in sections:
        print(f"\n{title}")
        print("-" * 40)
        wrapped = textwrap.fill(content, width=65)
        for line in wrapped.split('\n'):
            print(f"  {line}")


def print_statistics(weather_data):
    """打印统计信息"""
    print_header("📊 天气数据统计")

    forecast_days = weather_data['forecast_days']

    # 温度统计
    temps = [day['temp_avg'] for day in forecast_days]
    avg_temp = sum(temps) / len(temps)
    max_temp = max(day['temp_max'] for day in forecast_days)
    min_temp = min(day['temp_min'] for day in forecast_days)

    # 天气类型统计
    weather_counts = {}
    for day in forecast_days:
        weather = day['weather']
        weather_counts[weather] = weather_counts.get(weather, 0) + 1

    # 降水统计
    rainy_days = [day for day in forecast_days if day['precipitation'] > 0]
    total_precip = sum(day['precipitation'] for day in forecast_days)

    # 空气质量统计
    avg_aqi = sum(day['aqi'] for day in forecast_days) / len(forecast_days)

    print(f"🌡️ 温度统计:")
    print(f"  平均温度: {avg_temp:.1f}°C")
    print(f"  最高温度: {max_temp}°C")
    print(f"  最低温度: {min_temp}°C")

    print(f"\n🌤️ 天气类型:")
    for weather, count in weather_counts.items():
        print(f"  {get_weather_emoji(weather)} {weather}: {count}天")

    print(f"\n🌧️ 降水统计:")
    print(f"  雨天数量: {len(rainy_days)}天")
    print(f"  总降水量: {total_precip:.1f}mm")

    print(f"\n🌬️ 空气质量:")
    print(f"  平均AQI指数: {avg_aqi:.1f}")
    print(f"  空气质量等级: {get_aqi_level(avg_aqi)}")


def save_report(weather_data, analysis_result):
    """保存报告到文件"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{weather_data['city']}_天气分析_{timestamp}.txt"

    with open(filename, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write(f"智能天气分析报告\n")
        f.write("=" * 60 + "\n\n")

        f.write(f"城市: {weather_data['city']}\n")
        f.write(f"报告生成时间: {weather_data['generated_at']}\n")
        f.write(f"数据来源: {weather_data['data_source']}\n\n")

        f.write("天气预报:\n")
        f.write("-" * 40 + "\n")
        for day in weather_data['forecast_days']:
            f.write(f"{day['date']} {day['weekday']}: {day['emoji']} {day['weather']}\n")
            f.write(f"  温度: {day['temp_min']}°C ~ {day['temp_max']}°C\n")
            f.write(f"  湿度: {day['humidity']}%\n")
            if day['precipitation'] > 0:
                f.write(f"  降水: {day['precipitation']}mm\n")
            f.write("\n")

        f.write("\nAI智能分析:\n")
        f.write("=" * 60 + "\n")
        for key, value in analysis_result.items():
            if key != 'analysis_time':
                title = {
                    'summary': '天气趋势总结',
                    'health_advice': '健康建议',
                    'travel_tips': '出行建议',
                    'clothing_suggestion': '衣着建议',
                    'activity_recommendation': '活动推荐',
                    'air_quality_advice': '空气质量提示'
                }.get(key, key)

                f.write(f"\n{title}:\n")
                f.write("-" * 40 + "\n")
                f.write(f"{value}\n")

    print(f"\n✅ 报告已保存为: {filename}")


def main():
    """主程序"""
    clear_screen()

    print_header("🌤️ 欢迎使用智能天气分析系统")
    print("\n📝 系统说明:")
    print("  • 无需命令行参数，直接交互操作")
    print("  • 支持多城市天气查询")
    print("  • 提供AI智能分析和建议")
    print("  • 生成详细统计报告")
    print("  • 支持结果保存")

    # 主菜单选项
    main_options = {
        'query': "查询城市天气",
        'cities': "查看支持的城市",
        'save': "保存当前报告",
        'about': "关于本系统",
        'exit': "退出程序"
    }

    # 支持的城市的预设数据
    supported_cities = [
        "北京", "上海", "广州", "深圳", "杭州",
        "南京", "成都", "武汉", "西安", "重庆",
        "天津", "苏州", "郑州", "长沙", "青岛"
    ]

    current_weather_data = None
    current_analysis_result = None

    while True:
        print("\n" + "=" * 70)
        print_menu(main_options)
        choice = get_user_choice(main_options)

        if choice == 'exit':
            print("\n👋 感谢使用智能天气分析系统，再见！")
            break

        elif choice == 'query':
            clear_screen()
            print_header("查询城市天气")

            print("🏙️  支持的城市列表:")
            for i, city in enumerate(supported_cities, 1):
                print(f"  {i:2d}. {city}", end="\n" if i % 5 == 0 else "  ")
            if len(supported_cities) % 5 != 0:
                print()

            while True:
                city_input = input("\n👉 请输入城市名称 (或输入0返回主菜单): ").strip()

                if city_input == '0':
                    break

                if not city_input:
                    print("⚠️  请输入城市名称！")
                    continue

                try:
                    days_input = input("👉 请输入预报天数 (1-7，默认3天): ").strip()
                    days = int(days_input) if days_input.isdigit() else 3

                    if days < 1 or days > 7:
                        print("⚠️  天数范围应为1-7，已调整为3天")
                        days = 3

                    clear_screen()
                    print("🔄 正在生成天气数据...", end="")

                    # 模拟加载过程
                    for _ in range(3):
                        print(".", end="", flush=True)
                        time.sleep(0.3)
                    print()

                    # 生成天气数据
                    current_weather_data = generate_mock_weather(city_input, days)

                    print("🤖 正在进行智能分析...", end="")
                    for _ in range(3):
                        print(".", end="", flush=True)
                        time.sleep(0.3)
                    print()

                    # 生成AI分析
                    current_analysis_result = generate_ai_analysis(current_weather_data)

                    # 显示结果
                    clear_screen()
                    print_weather_forecast(current_weather_data)
                    print("\n")
                    print_ai_analysis(current_analysis_result)
                    print("\n")
                    print_statistics(current_weather_data)

                    input("\n👆 按Enter键返回主菜单...")
                    clear_screen()
                    break

                except Exception as e:
                    print(f"❌ 发生错误: {e}")
                    print("请重新输入...")

        elif choice == 'cities':
            clear_screen()
            print_header("支持的城市列表")
            print("\n🏙️  本系统支持以下城市:")
            print("-" * 40)

            # 按地区分组显示
            north_cities = ["北京", "天津", "西安", "郑州", "青岛"]
            south_cities = ["上海", "广州", "深圳", "杭州", "南京", "成都", "武汉", "重庆", "苏州", "长沙"]

            print("\n🌄 北方城市:")
            for i, city in enumerate(north_cities, 1):
                print(f"  {i:2d}. {city}", end="\n" if i % 5 == 0 else "  ")

            print("\n\n🌅 南方城市:")
            for i, city in enumerate(south_cities, 1):
                print(f"  {i:2d}. {city}", end="\n" if i % 5 == 0 else "  ")

            print("\n\n💡 提示: 您也可以输入其他城市名称尝试查询")
            input("\n👆 按Enter键返回主菜单...")
            clear_screen()

        elif choice == 'save':
            if current_weather_data and current_analysis_result:
                clear_screen()
                print_header("保存报告")
                save_report(current_weather_data, current_analysis_result)
                input("\n👆 按Enter键返回主菜单...")
                clear_screen()
            else:
                print("⚠️  请先查询天气数据！")
                input("\n👆 按Enter键继续...")
                clear_screen()

        elif choice == 'about':
            clear_screen()
            print_header("关于本系统")
            print("\n📚 系统信息:")
            print("  名称: 智能天气分析系统")
            print("  版本: 2.0")
            print("  类型: 交互式天气分析与建议工具")
            print("  语言: Python 3")

            print("\n🎯 主要功能:")
            print("  ✓ 多城市天气预报")
            print("  ✓ AI智能分析与建议")
            print("  ✓ 健康与出行建议")
            print("  ✓ 详细数据统计")
            print("  ✓ 报告保存功能")

            print("\n📊 数据说明:")
            print("  • 当前使用模拟数据进行演示")
            print("  • 实际应用中可接入真实天气API")
            print("  • 所有分析基于智能算法生成")

            print("\n👨‍💻 开发者:")
            print("  • AI大模型应用实践课程")
            print("  • 作业项目: 基于大模型的智能应用")

            input("\n👆 按Enter键返回主菜单...")
            clear_screen()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 感谢使用智能天气分析系统，再见！")
    except Exception as e:
        print(f"\n❌ 程序发生错误: {e}")
        print("请联系开发者获取帮助。")