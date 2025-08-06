# MCP本地工具项目

这是一个本地MCP服务器项目

## 安装
1. 确保已安装Python 3.10+
2. 克隆本项目
3. 安装依赖:
```bash
uv pip install -e .
```

## 使用
启动MCP服务器:
stdio mode: (直接由mcp client根据配置执行, 一般不用提前启动)
```bash
uv run main.py 1 stdio
```

streamable-http mode:
```bash
uv run main.py 2 stream
```

## API文档
- 获取当前时间:
```json
{
  "tool": "get_current_time",
  "timezone": "Asia/Shanghai"
}
```

## configuration
```json
{
  "mcpServers": {
    "local_tool_stdio": {
      "autoApprove": [],
      "disabled": false,
      "timeout": 60,
      "type": "stdio",
      "command": "uv",
      "args": [
        "run",
        "main.py",
        "1",
        "stdio"
      ]
    },
    "local_tool_streamable": {
      "disabled": true,
      "timeout": 60,
      "type": "streamable",
      "url": "http://127.0.0.1:21001"
    }
  }
}
```

## test
```bash
uv run pytest -s tests/server/test_mcp_client.py
```