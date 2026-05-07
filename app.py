"""SkyWay Airlines — ULTRA-STABLE ELITE AI Agent (Cloud Optimized)."""
import os
import gradio as gr
from dotenv import load_dotenv
from agent import AirlineAgent

load_dotenv()
bot = AirlineAgent()

# ── Styling (Cloud Optimized & Rock-Solid) ──────────────────────────────────
CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;600;700&family=JetBrains+Mono&display=swap');

:root {
    --primary: #00f2ff;
    --secondary: #7b2ff7;
    --accent: #ff00ea;
    --bg-dark: #05050a;
    --panel-bg: rgba(5, 5, 15, 0.95);
    --glass-border: rgba(0, 242, 255, 0.3);
}

/* Global Reset */
* { box-sizing: border-box; }
body, .gradio-container, .main {
    background-color: var(--bg-dark) !important;
    background-image: url('https://images.unsplash.com/photo-1614850523296-d8c1af93d400?auto=format&fit=crop&q=80&w=2070') !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
    color: #ffffff !important;
    margin: 0 !important;
    padding: 0 !important;
    min-height: 100vh !important; /* Changed from fixed height */
}

footer, .built-with-gradio, .svelte-1rjryqp { display: none !important; }

/* ── Stable Viewport ── */
#viewport {
    min-height: 100vh;
    display: flex;
    align-items: flex-start; /* Pin to top for iframe stability */
    justify-content: center;
    padding: 10px;
}

#main-panel {
    width: 100%;
    max-width: 1100px;
    height: 800px; /* Fixed height for iframe predictability */
    background: var(--panel-bg);
    backdrop-filter: blur(20px);
    border: 2px solid var(--glass-border);
    border-radius: 24px;
    box-shadow: 
        0 0 50px rgba(0, 242, 255, 0.1),
        0 0 100px rgba(0, 0, 0, 0.8);
    display: flex;
    flex-direction: column;
    overflow: hidden;
    position: relative;
    margin-top: 10px;
}

/* ── Header ── */
#header-area {
    padding: 20px 40px;
    background: linear-gradient(90deg, rgba(0, 242, 255, 0.15), transparent);
    border-bottom: 1.5px solid var(--glass-border);
    display: flex;
    justify-content: space-between;
    align-items: center;
}

#brand-text h1 {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 28px;
    color: #fff !important;
    text-shadow: 0 0 15px var(--primary);
    margin: 0;
    letter-spacing: 4px;
}

.status-badge {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 6px 16px;
    background: rgba(0, 242, 255, 0.1);
    border: 1px solid var(--primary);
    border-radius: 30px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: var(--primary);
}

/* ── Navigation ── */
#nav-pills {
    display: flex;
    gap: 10px;
    padding: 10px 40px;
    background: rgba(0,0,0,0.3);
}

.nav-btn {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(0, 242, 255, 0.2) !important;
    color: #fff !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 9px !important;
    font-weight: 700 !important;
    border-radius: 8px !important;
    padding: 8px 15px !important;
    transition: all 0.3s !important;
}

.nav-btn:hover {
    background: var(--primary) !important;
    color: #000 !important;
    box-shadow: 0 0 15px var(--primary) !important;
}

/* ── Chatbot ── */
#chatbot-window {
    flex: 1;
    background: transparent !important;
    border: none !important;
}

#chatbot-window .message-wrap {
    padding: 20px 40px !important;
}

#chatbot-window .message.bot {
    background: rgba(10, 15, 30, 0.8) !important;
    border: 1px solid var(--glass-border) !important;
    color: #fff !important;
    border-radius: 15px 15px 15px 0px !important;
}

#chatbot-window .message.user {
    background: linear-gradient(135deg, var(--secondary), var(--accent)) !important;
    color: #fff !important;
    border-radius: 15px 15px 0px 15px !important;
}

/* ── Input Box ── */
#input-container {
    padding: 20px 40px 30px;
    background: rgba(0,0,0,0.5);
    border-top: 1.5px solid var(--glass-border);
}

#msg-box textarea {
    background: rgba(0, 0, 0, 0.7) !important;
    border: 1.5px solid var(--glass-border) !important;
    color: var(--primary) !important;
    font-family: 'JetBrains Mono', monospace !important;
    border-radius: 15px !important;
}

#send-btn {
    background: linear-gradient(to right, var(--primary), var(--secondary)) !important;
    color: #000 !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 900 !important;
    border-radius: 15px !important;
    height: 50px !important;
}

.blink { animation: blinker 2s linear infinite; }
@keyframes blinker { 50% { opacity: 0; } }

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-thumb { background: var(--primary); border-radius: 10px; }
"""

WELCOME_MD = """
# 🛡️ SYSTEM SECURE: SKYWAY ELITE
---
Welcome to the grid. All systems operational.

**MISSION MODULES:**
*   ✈️ **TRAJECTORY SEARCH** | 🎫 **SYNC BOOKING** | 📡 **NODE STATUS**

*Awaiting command sequence...*
"""

def respond(message, history):
    if not message.strip():
        return history, ""
    
    legacy_history = []
    if history:
        for m in history:
            if m["role"] == "user":
                legacy_history.append([m["content"], None])
            elif m["role"] == "assistant" and legacy_history:
                legacy_history[-1][1] = m["content"]
            
    reply = bot.chat(message, legacy_history)
    
    new_history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": reply}
    ]
    return new_history, ""

# ── Build Interface ───────────────────────────────────────────────────────────
with gr.Blocks() as demo:
    
    # Force dark mode
    demo.load(None, None, None, js="() => { document.body.classList.add('dark'); }")
    
    with gr.Group(elem_id="viewport"):
        with gr.Column(elem_id="main-panel"):
            
            # Header
            with gr.Row(elem_id="header-area"):
                gr.HTML('<div id="brand-text"><h1>SKYWAY ELITE</h1></div>')
                gr.HTML('<div class="status-badge"><span class="blink">●</span> ENCRYPTED</div>')
            
            # Navigation
            with gr.Row(elem_id="nav-pills"):
                btn_search = gr.Button("SEARCH TRAJECTORY", elem_classes=["nav-btn"])
                btn_booking = gr.Button("SYNC MODULE", elem_classes=["nav-btn"])
                btn_status = gr.Button("NODE TELEMETRY", elem_classes=["nav-btn"])
            
            # Chatbot
            chatbot = gr.Chatbot(
                value=[{"role": "assistant", "content": WELCOME_MD}],
                elem_id="chatbot-window",
                show_label=False
            )
            
            # Input
            with gr.Row(elem_id="input-container"):
                msg_input = gr.Textbox(
                    placeholder="ENTER COMMAND VECTOR...",
                    show_label=False,
                    scale=8,
                    elem_id="msg-box"
                )
                send_btn = gr.Button("EXECUTE", elem_id="send-btn", scale=2)

            # Event listeners
            send_btn.click(respond, [msg_input, chatbot], [chatbot, msg_input])
            msg_input.submit(respond, [msg_input, chatbot], [chatbot, msg_input])
            
            # Auto-Executing Handlers
            btn_search.click(lambda: "Search flights from JFK to LAX on 2026-12-20", None, msg_input).then(
                respond, [msg_input, chatbot], [chatbot, msg_input]
            )
            btn_booking.click(lambda: "Show my booking SWAB1234", None, msg_input).then(
                respond, [msg_input, chatbot], [chatbot, msg_input]
            )
            btn_status.click(lambda: "Check flight status SW101", None, msg_input).then(
                respond, [msg_input, chatbot], [chatbot, msg_input]
            )

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True,
        css=CSS,
        theme=gr.themes.Default()
    )
