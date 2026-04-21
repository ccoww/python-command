# 命令模式（Command）示例：Simple Remote Control（Python）

> 对应示例文件：`remote_control.py`

## 1. 模式原理

### 1.1 意图（Intent）
将请求封装为对象，从而让你可用不同请求对调用者参数化，并支持请求排队、记录日志、撤销等扩展。

一句话：**把“做什么事”封装成命令对象，调用者只负责触发。**

### 1.2 适用场景
当你满足以下任一情况时，适合使用命令模式：

- 希望将“请求发起者”和“请求执行者”解耦。
- 需要支持撤销/重做、操作历史或事务式回滚。
- 需要将操作封装后统一调度（队列、宏命令、日志回放）。

### 1.3 关键参与者
- **Command（命令接口）**：`Command`
- **ConcreteCommand（具体命令）**：`LightOnCommand`、`LightOffCommand`
- **Receiver（接收者）**：`Light`
- **Invoker（调用者）**：`SimpleRemoteControl`
- **Client（客户端）**：`main`（负责装配命令与接收者）

### 1.4 与教材 / GoF 描述对照
- GoF 关注点：命令对象绑定接收者及其动作，调用者不直接调用接收者业务方法。
- 本示例中：
  - `SimpleRemoteControl` 只持有 `Command` 并触发 `execute()`；
  - `LightOnCommand` / `LightOffCommand` 内部封装对 `Light` 的调用；
  - `SimpleRemoteControl` 记录 `_last_command`，通过 `undo()` 演示撤销。

### 1.5 Mermaid 简易类图

```mermaid
classDiagram
    class Command {
      <<abstract>>
      +execute()
      +undo()
    }

    class LightOnCommand
    class LightOffCommand
    class NoCommand

    Command <|-- LightOnCommand
    Command <|-- LightOffCommand
    Command <|-- NoCommand

    class Light {
      +on()
      +off()
    }

    class SimpleRemoteControl {
      -_slot: Command
      -_last_command: Command
      +set_command(command)
      +button_was_pressed()
      +undo_button_was_pressed()
    }

    LightOnCommand o--> Light
    LightOffCommand o--> Light
    SimpleRemoteControl o--> Command
```

---

## 2. 示例故事与代码映射

### 2.1 示例故事
把客厅灯接入一个简易遥控器：按键只知道“触发命令”，不关心灯怎么开关；同时支持“撤销上一步”。

### 2.2 一一对应关系

| 业务概念 | 代码元素 | 说明 |
|---|---|---|
| 统一命令抽象 | `Command` | 约束 `execute()` 与 `undo()` |
| 开灯命令 | `LightOnCommand` | 将“开灯请求”对象化 |
| 关灯命令 | `LightOffCommand` | 将“关灯请求”对象化 |
| 执行者 | `Light` | 真正执行业务动作 |
| 调用者 | `SimpleRemoteControl` | 仅触发命令，不直接操作 Light |
| 组装入口 | `main()` | 装配命令对象并演示按键与撤销 |

### 2.3 运行时调用主线
1. 客户端创建 `Light`（接收者）和具体命令对象。
2. 把命令注入 `SimpleRemoteControl.set_command(...)`。
3. 按下按钮触发 `execute()`。
4. 记录最后命令并通过 `undo()` 撤销。

---

## 3. 运行说明

### 3.1 目录结构

```text
python-command/
└─ remote_control.py
```

### 3.2 依赖与版本
- **Python**：建议 `3.10+`
- **第三方库**：无（仅标准库 `abc`）
- **JDK**：N/A（本仓库为 Python 示例）

### 3.3 运行命令
在 `python-command/` 目录下执行：

```bash
python3 remote_control.py
```

Windows（若 `python3` 不可用）可使用：

```bash
python remote_control.py
```

### 3.4 预期输出（示例）

```text
Living Room light is ON
Living Room light is OFF
Undo last command:
Living Room light is ON
```

---

## 4. 运行截图 + 图注

<img width="230" height="89" alt="image" src="https://github.com/user-attachments/assets/2a037d8a-9464-4c1c-a951-f00fe18899cb" />


**图 1 图注：**
遥控器连续执行开灯、关灯后，调用 `undo` 能恢复到上一步状态，说明请求已被封装为命令对象，且调用者与接收者实现了解耦。
