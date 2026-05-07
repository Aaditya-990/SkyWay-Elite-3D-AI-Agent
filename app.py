"""SkyWay Airlines — ROCK-SOLID 3D ELITE AI Agent (Gradio UI)."""
import os
import gradio as gr
from dotenv import load_dotenv
from agent import AirlineAgent

load_dotenv()
bot = AirlineAgent()

# ── Styling (Final Robustness & Sharpness) ───────────────────────────────────
CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;600;700&family=JetBrains+Mono&display=swap');

:root {
    --primary: #00f2ff;
    --secondary: #7b2ff7;
    --accent: #ff00ea;
    --bg-dark: #05050a;
    --panel-bg: rgba(5, 5, 15, 0.9);
    --glass-border: rgba(0, 242, 255, 0.2);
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
    min-height: 100vh !important;
}

/* Force dark mode background for sub-elements */
.main, .container { background-color: transparent !important; }

footer, .built-with-gradio, .svelte-1rjryqp { display: none !important; }

/* ── 3D Dashboard Viewport ── */
#viewport {
    perspective: 2500px;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 15px;
}

#main-panel {
    width: 100%;
    max-width: 1000px;
    height: 88vh;
    background: var(--panel-bg);
    border: 1.5px solid var(--glass-border);
    border-radius: 35px;
    box-shadow: 
        0 80px 150px rgba(0,0,0,1),
        0 0 40px rgba(0, 242, 255, 0.05) inset;
    display: flex;
    flex-direction: column;
    overflow: hidden;
    transform: rotateX(4deg) rotateY(-2deg);
    transition: transform 0.5s ease;
    position: relative;
}

#main-panel:hover {
    transform: rotateX(1deg) rotateY(-0.5deg);
}

/* ── Header ── */
#header-area {
    padding: 25px 40px;
    background: rgba(0, 242, 255, 0.1);
    border-bottom: 1.5px solid var(--glass-border);
    display: flex;
    justify-content: space-between;
    align-items: center;
}

#brand-text h1 {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 30px;
    color: #fff !important;
    text-shadow: 0 0 20px var(--primary);
    margin: 0;
    letter-spacing: 4px;
}

.status-badge {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 16px;
    background: rgba(0, 242, 255, 0.15);
    border: 1px solid var(--primary);
    border-radius: 30px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: var(--primary);
    box-shadow: 0 0 10px rgba(0, 242, 255, 0.3);
}

/* ── Navigation ── */
#nav-pills {
    display: flex;
    gap: 12px;
    padding: 12px 40px;
    background: rgba(0,0,0,0.4);
}

.nav-btn {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: #fff !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 10px !important;
    font-weight: 700 !important;
    border-radius: 12px !important;
    cursor: pointer !important;
    transition: all 0.3s !important;
}

.nav-btn:hover {
    background: var(--primary) !important;
    color: #000 !important;
    transform: translateY(-2px) !important;
}

/* ── Chatbot ── */
#chatbot-window {
    flex: 1;
    background: transparent !important;
    border: none !important;
}

#chatbot-window .message-wrap {
    padding: 25px 40px !important;
}

#chatbot-window .message.bot {
    background: rgba(10, 15, 30, 0.9) !important;
    border: 1px solid var(--glass-border) !important;
    color: #fff !important;
    border-radius: 20px 20px 20px 0px !important;
    box-shadow: 5px 5px 15px rgba(0,0,0,0.5) !important;
}

#chatbot-window .message.user {
    background: linear-gradient(135deg, var(--secondary), var(--accent)) !important;
    color: #fff !important;
    border-radius: 20px 20px 0px 20px !important;
    font-weight: 600 !important;
}

/* ── Input Box ── */
#input-container {
    padding: 20px 40px 30px;
    background: rgba(0,0,0,0.6);
    border-top: 1.5px solid var(--glass-border);
}

#msg-box textarea {
    background: rgba(0, 0, 0, 0.8) !important;
    border: 2px solid var(--glass-border) !important;
    color: var(--primary) !important;
    font-family: 'JetBrains Mono', monospace !important;
    border-radius: 20px !important;
    padding: 15px 25px !important;
}

#send-btn {
    background: linear-gradient(to right, var(--primary), var(--secondary)) !important;
    color: #000 !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 900 !important;
    border-radius: 20px !important;
    height: 55px !important;
}

#send-btn:hover {
    transform: scale(1.05) !important;
    box-shadow: 0 0 30px var(--primary) !important;
}

/* Animations */
.blink { animation: blinker 2s linear infinite; }
@keyframes blinker { 50% { opacity: 0; } }

::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-thumb { background: var(--primary); border-radius: 10px; }
"""

WELCOME_MD = """
# 🛡️ SYSTEM ONLINE: SKYWAY ELITE
---
Greetings. The grid is active. 

**QUICK COMMAND MODULES:**
*   ✈️ **TRAJECTORY SEARCH:** Auto-locate flight vectors.
*   🎫 **SYNC BOOKING:** Retrieve elite reservation records.
*   📡 **NODE STATUS:** Real-time telemetry feed.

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
with gr.Blocks(css=CSS, theme=gr.themes.Default()) as demo:
    
    # Force dark mode
    demo.load(None, None, None, js="() => { document.body.classList.add('dark'); }")
    
    with gr.Group(elem_id="viewport"):
        with gr.Column(elem_id="main-panel"):
            
            # Header
            with gr.Row(elem_id="header-area"):
                gr.HTML('<div id="brand-text"><h1>SKYWAY ELITE</h1></div>')
                gr.HTML('<div class="status-badge"><span class="blink">●</span> ENCRYPTED LINK</div>')
            
            # Navigation (Auto-Executing Buttons)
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
        allowed_paths=["."], # Crucial for serving local bg.jpg
        show_error=True
    )
