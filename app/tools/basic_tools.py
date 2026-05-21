from asyncio import subprocess

from langchain_core.tools import tool
from playwright.sync_api import sync_playwright

@tool
def get_system_status():
    """Lấy trạng thái hệ thống của Parrot-Agent."""
    return "Parrot-Agent đang hoạt động ổn định trên nền tảng Qwen3 & LangGraph."

@tool
def get_weather(location: str):
    """Lấy thông tin thời tiết hiện tại của một địa điểm cụ thể."""
    # Đây là dữ liệu giả lập (mock data).
    return f"Thời tiết tại {location} hiện tại là 28 độ C, trời nắng đẹp."


@tool
def run_terminal_command(command: str):
    """Run terminal command."""

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    return result.stdout

@tool
def click_mouse(x: int, y: int):
    """Mô phỏng thao tác click chuột tại tọa độ (x, y) trên màn hình."""
    print(f"Mô phỏng: Agent vừa click chuột tại tọa độ ({x}, {y})")
    return "clicked"

@tool
def type_text(text: str):
    """Mô phỏng thao tác gõ văn bản vào giao diện hiện tại."""
    print(f"Mô phỏng: Agent vừa gõ văn bản: '{text}'")
    return "typed"

@tool
def search_google(query: str):
    """Tìm kiếm thông tin trên Google bằng trình duyệt Playwright."""

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto("https://google.com")

        page.fill("textarea", query)

        page.keyboard.press("Enter")

        return "done"
    
tools = [get_system_status, get_weather, run_terminal_command, click_mouse, type_text, search_google]