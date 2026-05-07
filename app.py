"""SkyWay Airlines — ABSOLUTELY STATIC ELITE AI Agent (Cloud Optimized)."""
import os
import gradio as gr
from dotenv import load_dotenv
from agent import AirlineAgent

load_dotenv()
bot = AirlineAgent()

# ── Styling (Absolute Stability Focus) ──────────────────────────────────────
CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;600;700&family=JetBrains+Mono&display=swap');

:root {
    --primary: #00f2ff;
    --secondary: #7b2ff7;
    --accent: #ff00ea;
    --bg-dark: #05050a;
    --panel-bg: rgba(10, 10, 25, 0.98);
    --glass-border: rgba(0, 242, 255, 0.4);
}

/* Global Stability */
* { box-sizing: border-box; transform: none !important; transition: none !important; }
body, .gradio-container, .main {
    background-color: var(--bg-dark) !important;
    background-image: url('https://images.unsplash.com/photo-1614850523296-d8c1af93d400?auto=format&fit=crop&q=80&w=2070') !important;
    background-size: cover !important;
    background-position: center !important;
    color: #ffffff !important;
    margin: 0 !important;
    padding: 0 !important;
}

footer, .built-with-gradio, .svelte-1rjryqp { display: none !important; }

/* ── Static Main Panel ── */
#main-panel {
    width: 95% !important;
    max-width: 1000px !important;
    height: 800px !important;
    margin: 20px auto !important;
    background: var(--panel-bg) !important;
    border: 2px solid var(--glass-border) !important;
    border-radius: 20px !important;
    display: flex !important;
    flex-direction: column !important;
    overflow: hidden !important;
    box-shadow: 0 0 40px rgba(0,0,0,1) !important;
    position: relative !important;
    top: 0 !important;
    left: 0 !important;
}

/* ── Header ── */
#header-area {
    padding: 20px 30px;
    background: rgba(0, 242, 255, 0.1);
    border-bottom: 2px solid var(--glass-border);
    display: flex;
    justify-content: space-between;
    align-items: center;
}

#brand-text h1 {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 26px;
    color: var(--primary) !important;
    margin: 0;
    letter-spacing: 3px;
}

.status-badge {
    padding: 5px 15px;
    border: 1px solid var(--primary);
    border-radius: 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: var(--primary);
}

/* ── Navigation ── */
#nav-pills {
    display: flex;
    gap: 10px;
    padding: 10px 30px;
    background: rgba(0,0,0,0.5);
}

.nav-btn {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid var(--glass-border) !important;
    color: #fff !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 10px !important;
    border-radius: 5px !important;
    cursor: pointer !important;
}

/* ── Chatbot ── */
#chatbot-window {
    flex: 1 !important;
    background: transparent !important;
    border: none !important;
}

#chatbot-window .message.bot {
    background: rgba(0, 0, 0, 0.8) !important;
    border: 1px solid var(--glass-border) !important;
    color: #fff !important;
}

#chatbot-window .message.user {
    background: var(--secondary) !important;
    color: #fff !important;
}

/* ── Input ── */
#input-container {
    padding: 15px 30px 25px;
    background: rgba(0,0,0,0.7);
    border-top: 2px solid var(--glass-border);
}

#msg-box textarea {
    background: #000 !important;
    border: 1px solid var(--glass-border) !important;
    color: var(--primary) !important;
}

#send-btn {
    background: var(--primary) !important;
    color: #000 !important;
    font-weight: 900 !important;
}

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-thumb { background: var(--primary); }
"""

WELCOME_MD = """
# 🛡️ SYSTEM LOCKED: SKYWAY ELITE
---
**STATUS:** STATIONARY & SECURE

**ACTIVE MODULES:**
*   ✈️ **SEARCH** | 🎫 **SYNC** | 📡 **STATUS**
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
    
    with gr.Column(elem_id="main-panel"):
        
        # Header
        with gr.Row(elem_id="header-area"):
            gr.HTML('<div id="brand-text"><h1>SKYWAY ELITE</h1></div>')
            gr.HTML('<div class="status-badge">● SECURE</div>')
        
        # Navigation
        with gr.Row(elem_id="nav-pills"):
            btn_search = gr.Button("SEARCH", elem_classes=["nav-btn"])
            btn_booking = gr.Button("SYNC", elem_classes=["nav-btn"])
            btn_status = gr.Button("STATUS", elem_classes=["nav-btn"])
        
        # Chatbot
        chatbot = gr.Chatbot(
            value=[{"role": "assistant", "content": WELCOME_MD}],
            elem_id="chatbot-window",
            show_label=False
        )
        
        # Input
        with gr.Row(elem_id="input-container"):
            msg_input = gr.Textbox(
                placeholder="ENTER COMMAND...",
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
