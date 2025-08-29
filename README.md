# 餐厅点菜系统服务器端

这是一个使用 Python Flask 框架开发的餐厅点菜系统服务器端。

## 功能特点

- 菜品管理（添加、查询）
- 订单管理（创建、查询、更新状态）
- RESTful API 设计
- 数据库存储

## 安装要求

1. Python 3.7+
2. MySQL 数据库

## 安装步骤

1. 克隆仓库：
   ```bash
   git clone https://github.com/MoheiTao/restaurant-order-system-server.git
   cd restaurant-order-system-server
   ```

2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

3. 配置数据库：
   - 在 MySQL 中创建数据库
   - 修改 `app.py` 中的数据库连接配置

4. 运行应用：
   ```bash
   python app.py
   ```

## API 文档

### 菜品相关

- GET /dishes - 获取所有菜品
- POST /dishes - 添加新菜品

### 订单相关

- POST /orders - 创建新订单
- GET /orders/<order_id> - 获取订单详情
- PUT /orders/<order_id>/status - 更新订单状态

## 开发者

MoheiTao

## 许可证

MIT License
