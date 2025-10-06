@echo off
echo ================================
echo SQLite 数据库初始化脚本
echo ================================
echo.

echo 使用 SQLite 数据库,无需安装 PostgreSQL
echo 数据库文件将保存在: backend\data\mathdb.db
echo.

echo 正在初始化数据表...
cd ..\backend
uv run python -m app.core.init_db

echo.
echo 数据库初始化完成!
echo.
pause