from langgraph.graph import StateGraph, END 
## END là một hằng số đặc biệt để đánh dấu kết thúc luồng còn StateGraph là lớp để xây dựng đồ thị trạng thái
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver
from typing import TypedDict, Annotated, Sequence
import operator
from langchain_core.messages import BaseMessage
from app.core.factory import get_llm
from app.tools.basic_tools import tools

# 1. Định nghĩa trạng thái của Agent (State)
class AgentState(TypedDict):
    # Lưu lịch sử tin nhắn, mới nhất sẽ được thêm vào (append)
    messages: Annotated[Sequence[BaseMessage], operator.add]

# 2. Khởi tạo LLM và gắn công cụ vào
llm = get_llm()
llm_with_tools = llm.bind_tools(tools)


print(f"🚀 Đã khởi tạo LLM: {llm.__class__.__name__} với công cụ: {[tool.name for tool in tools]}")
print("📊 Đang xây dựng đồ thị trạng thái cho Parrot-Agent...")
print("📊 Đồ thị trạng thái đã được xây dựng thành công!")
print("🚀 Parrot-Agent đã sẵn sàng hoạt động!")
print(f"LLM trước khi bind tools: {llm}")
print(f"LLM sau khi bind tools: {llm_with_tools}")


# 3. Định nghĩa các Node (Nút xử lý)
def call_model(state: AgentState):
    messages = state['messages']
    
    print("\n" + "="*50)
    print("📝 PROMPT CHUẨN BỊ GỬI CHO LLM:")
    for msg in messages:
        print(f"[{msg.__class__.__name__}]: {msg.content}")
    print("="*50 + "\n")
    
    response = llm_with_tools.invoke(messages)
    if response.tool_calls:
        print(f"🤖 AI quyết định gọi Tool: {response.tool_calls}")
    else:
        print(f"🤖 AI trả lời trực tiếp: {response.content}")
    return {"messages": [response]}

# 4. Thiết lập luồng chạy (Workflow)
workflow = StateGraph(AgentState)

# Thêm các nút vào đồ thị
workflow.add_node("agent", call_model)
workflow.add_node("action", ToolNode(tools))

# Thiết lập điểm bắt đầu
workflow.set_entry_point("agent")

# Định nghĩa logic rẽ nhánh (Conditional Edges)
def should_continue(state: AgentState):
    last_message = state['messages'][-1]
    # Nếu LLM muốn gọi tool, đi đến node 'action'
    if last_message.tool_calls:
        return "continue"
    # Nếu không, kết thúc cuộc hội thoại
    return "end"

workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "continue": "action",
        "end": END
    }
)

# Kết nối node action quay lại node agent để suy luận tiếp kết quả từ tool
workflow.add_edge("action", "agent")

# 5. Biên dịch Graph (Có kèm theo Bộ nhớ)
memory = MemorySaver()

parrot_agent = workflow.compile(checkpointer=memory)