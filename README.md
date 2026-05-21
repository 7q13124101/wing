# 🦅 Wing AI Assistant - v1.0 (Wingstar Platform)

Wing là trợ lý AI thông minh được tích hợp trực tiếp trên nền tảng web Wingstar. Hệ thống sử dụng kiến trúc RAG (Retrieval-Augmented Generation) kết hợp với các mô hình ngôn ngữ lớn cục bộ (Local LLM) để phản hồi thông tin sản phẩm, dịch vụ và hỗ trợ khách hàng một cách chính xác, bảo mật và tức thì.

## 🚀 Tính năng cốt lõi (v1.0)
- **RAG-powered Q&A:** Trả lời chính xác dựa trên kho tài liệu nội bộ được nhúng (embedded) thông qua `sentence-transformers`.
- **Hybrid Database Architecture:** Lưu trữ dữ liệu nghiệp vụ trên MySQL và truy vấn ngữ nghĩa tốc độ cao qua Vector DB độc lập.
- **Human Fallback:** Tự động nhận diện các truy vấn nằm ngoài phạm vi tài liệu và điều hướng hỗ trợ về cho nhân viên thật.
- **Lighweight Chat Widget:** Giao diện bong bóng chat nhỏ gọn, tối ưu trên cả Desktop và Mobile.

## 🛠️ Công nghệ sử dụng
- **Backend:** Python (FastAPI) hoặc Java (Spring Boot)
- **Frontend:** React / Vue.js hoặc Vanilla JS Widget
- **AI/LLM Core:** LangChain / LangGraph, sentence-transformers, Qwen3 (Local)
- **Databases:** MySQL (Transactional) & ChromaDB / Qdrant (Vector Store)
- **DevOps:** Docker, Docker Compose

## 💻 Hướng dẫn triển khai nhanh (Local Development)

### 1. Khởi chạy toàn bộ hạ tầng bằng Docker
Hệ thống đã được đóng gói sẵn qua Docker Compose bao gồm App Backend, Frontend, MySQL và Vector DB.

```bash
# Clone dự án về máy
git clone [https://github.com/your-organization/wing-ai-assistant.git](https://github.com/your-organization/wing-ai-assistant.git)
cd wing-ai-assistant

# Tạo file cấu hình môi trường
cp backend/.env.example backend/.env

# Khởi chạy hệ thống bằng Docker Compose
docker compose up -d --build