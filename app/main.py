from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from app.agents.wing_graph import parrot_agent
from app.agents.promts import get_system_prompt_with_rag

app = FastAPI(title="Parrot-Agent API", description="Hệ thống Agent tự hành dựa trên LangGraph & Qwen3")

# Định nghĩa cấu trúc yêu cầu đầu vào
class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default_user_1"  # Thêm session ID mặc định

@app.get("/")
def root():
    return {"status": "online", "agent": "Parrot-Agent", "engine": "LangGraph"}

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        # Khởi tạo trạng thái ban đầu với tin nhắn từ người dùng
        initial_state = {
            "messages": [HumanMessage(content=request.message)]
        }
        
        # Cấu hình thread_id để LangGraph biết cần nạp lại bộ nhớ của cuộc hội thoại nào
        config = {"configurable": {"thread_id": request.thread_id}}
        
        # Chạy Agent qua vòng lặp LangGraph
        result = await parrot_agent.ainvoke(initial_state, config=config)
        
        # Lấy tin nhắn cuối cùng (phản hồi của Agent)
        final_message = result["messages"][-1]
        
        return {
            "answer": final_message.content,
            "history_length": len(result["messages"])
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

prompt = get_system_prompt_with_rag()
print(f'promt 😒: {prompt}')

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)