# Todo 工具

一个简单的命令行 Todo 工具，支持添加、列出和删除任务。

## 功能

- `add`: 添加新任务
- `list`: 列出所有任务
- `delete`: 删除指定任务

## 使用方法

### 添加任务

```bash
python todo.py add 完成项目报告
```

### 列出任务

```bash
python todo.py list
```

### 删除任务

```bash
python todo.py delete 1
```

删除索引为 1 的任务（索引从 1 开始）。

## 数据存储

任务数据存储在当前目录下的 `todos.json` 文件中。

## 示例

```bash
# 添加任务
python todo.py add 买菜
python todo.py add 写代码
python todo.py add 跑步

# 列出任务
python todo.py list

# 删除任务
python todo.py delete 2
```