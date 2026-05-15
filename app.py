"""SkyWay Airlines — ELITE 3D AI Agent (Ultra-Premium Visuals)."""
import os
import gradio as gr
from dotenv import load_dotenv
from agent import AirlineAgent

load_dotenv()
bot = AirlineAgent()

# ── Ultra-Premium CSS (Glassmorphism & Neon) ──────────────────────────────────
CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;600;700&family=JetBrains+Mono&family=Space+Grotesk:wght@300;700&display=swap');

:root {
    --primary: #00f2ff;
    --secondary: #7b2ff7;
    --accent: #ff00ea;
    --bg-dark: #020205;
    --panel-bg: rgba(10, 10, 25, 0.7);
    --glass-border: rgba(0, 242, 255, 0.3);
    --glow: 0 0 20px rgba(0, 242, 255, 0.2);
}

/* Base Body & Container */
* { box-sizing: border-box; }
body, .gradio-container {
    background-color: var(--bg-dark) !important;
    background-image: 
        radial-gradient(circle at 50% 50%, rgba(0, 242, 255, 0.05), transparent 70%),
        url('https://images.unsplash.com/photo-1451187580459-43490279c0fa?q=80&w=2072&auto=format&fit=crop') !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
    color: #ffffff !important;
    font-family: 'Inter', sans-serif !important;
}

/* Hide Branding */
footer, .built-with-gradio, .svelte-1rjryqp { display: none !important; }

/* ── Main Panel ── */
#main-panel {
    width: 98% !important;
    max-width: 1100px !important;
    height: 850px !important;
    margin: 30px auto !important;
    background: var(--panel-bg) !important;
    backdrop-filter: blur(25px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(25px) saturate(180%) !important;
    border: 1px solid var(--glass-border) !important;
    border-radius: 24px !important;
    display: flex !important;
    flex-direction: column !important;
    overflow: hidden !important;
    box-shadow: 0 0 100px rgba(0,0,0,0.8), inset 0 0 40px rgba(0, 242, 255, 0.05) !important;
    position: relative !important;
}

/* Corner Accents */
#main-panel::before {
    content: '';
    position: absolute;
    top: 0; left: 0; width: 40px; height: 40px;
    border-top: 2px solid var(--primary);
    border-left: 2px solid var(--primary);
    pointer-events: none;
    z-index: 100;
}
#main-panel::after {
    content: '';
    position: absolute;
    bottom: 0; right: 0; width: 40px; height: 40px;
    border-bottom: 2px solid var(--primary);
    border-right: 2px solid var(--primary);
    pointer-events: none;
    z-index: 100;
}

/* ── Header ── */
#header-area {
    padding: 25px 40px;
    background: linear-gradient(180deg, rgba(0, 242, 255, 0.08) 0%, transparent 100%);
    border-bottom: 1px solid var(--glass-border);
    display: flex;
    justify-content: space-between;
    align-items: center;
}

#brand-text h1 {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: 28px;
    color: var(--primary) !important;
    margin: 0;
    letter-spacing: 5px;
    text-shadow: 0 0 15px rgba(0, 242, 255, 0.5);
}

.status-badge {
    padding: 6px 18px;
    background: rgba(0, 242, 255, 0.05);
    border: 1px solid var(--primary);
    border-radius: 30px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    font-weight: 700;
    color: var(--primary);
    box-shadow: var(--glow);
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0% { opacity: 1; box-shadow: 0 0 10px rgba(0, 242, 255, 0.2); }
    50% { opacity: 0.7; box-shadow: 0 0 25px rgba(0, 242, 255, 0.4); }
    100% { opacity: 1; box-shadow: 0 0 10px rgba(0, 242, 255, 0.2); }
}

/* ── Navigation ── */
#nav-pills {
    display: flex;
    gap: 15px;
    padding: 15px 40px;
    background: rgba(0, 0, 0, 0.3);
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.nav-btn {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    color: #fff !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    font-size: 11px !important;
    border-radius: 8px !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    letter-spacing: 1px !important;
    min-width: 120px !important;
}

.nav-btn:hover {
    background: rgba(0, 242, 255, 0.1) !important;
    border-color: var(--primary) !important;
    box-shadow: 0 0 15px rgba(0, 242, 255, 0.2) !important;
    transform: translateY(-2px) !important;
}

/* ── Chatbot ── */
#chatbot-window {
    flex: 1 !important;
    background: transparent !important;
    border: none !important;
    padding: 20px 40px !important;
}

#chatbot-window .message-wrap {
    gap: 20px !important;
}

#chatbot-window .message.bot {
    background: rgba(15, 15, 30, 0.8) !important;
    backdrop-filter: blur(10px) !important;
    border: 1px solid var(--glass-border) !important;
    color: #fff !important;
    border-radius: 0 16px 16px 16px !important;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3) !important;
}

#chatbot-window .message.user {
    background: linear-gradient(135deg, var(--secondary), #4f10a8) !important;
    color: #fff !important;
    border-radius: 16px 0 16px 16px !important;
    box-shadow: 0 4px 15px rgba(123, 47, 247, 0.3) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
}

/* ── Input ── */
#input-container {
    padding: 25px 40px 35px;
    background: rgba(0,0,0,0.4);
    border-top: 1px solid var(--glass-border);
}

#msg-box textarea {
    background: rgba(0, 0, 0, 0.6) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 12px !important;
    color: #fff !important;
    padding: 15px !important;
    font-family: 'Space Grotesk', sans-serif !important;
}

#msg-box textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 15px rgba(0, 242, 255, 0.1) !important;
}

#send-btn {
    background: var(--primary) !important;
    color: #020205 !important;
    font-family: 'Orbitron', sans-serif !important;
    font-weight: 900 !important;
    border-radius: 12px !important;
    text-shadow: none !important;
    box-shadow: 0 0 20px rgba(0, 242, 255, 0.3) !important;
    transition: all 0.3s ease !important;
}

#send-btn:hover {
    transform: scale(1.05) !important;
    box-shadow: 0 0 30px rgba(0, 242, 255, 0.5) !important;
}

/* ── Scrollbars ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { 
    background: rgba(0, 242, 255, 0.2); 
    border-radius: 10px;
}
::-webkit-scrollbar-thumb:hover { background: var(--primary); }

/* Scan-line visual effect */
.scanline {
    width: 100%;
    height: 100px;
    z-index: 200;
    background: linear-gradient(0deg, rgba(0, 242, 255, 0.05) 0%, transparent 100%);
    opacity: 0.1;
    position: absolute;
    bottom: 100%;
    animation: scanline 8s linear infinite;
    pointer-events: none;
}

@keyframes scanline {
    0% { bottom: 100%; }
    100% { bottom: -100px; }
}
"""

WELCOME_MD = """
# 💠 NEURAL_LINK: SKYWAY ELITE V2.0
---
**STATUS:** `OPERATIONAL` | **ENCRYPTION:** `AES-512`

**ELITE MODULES DETECTED:**
*   ✈️ **SEARCH_VOYAGE** — Find global flight trajectories.
*   🎫 **SYNC_IDENTITY** — Retrieve secure PNR records.
*   📡 **TRACK_VECTOR** — Monitor real-time status.

*How may I assist your transit today, Commander?*
"""

def respond(message, history):
    if not message.strip():
        return history, ""
    
    # Gradio 5/6 compatible history handling
    legacy_history = []
    if history:
        for pair in history:
            # Handles both list-of-lists and new object formats if needed
            if isinstance(pair, (list, tuple)):
                legacy_history.append(pair)
            elif isinstance(pair, dict):
                # Fallback for new message objects
                if pair.get("role") == "user":
                    legacy_history.append([pair["content"], None])
                elif pair.get("role") == "assistant" and legacy_history:
                    legacy_history[-1][1] = pair["content"]
            
    reply = bot.chat(message, legacy_history)
    
    new_history = history + [[message, reply]]
    return new_history, ""

# ── Build Elite Interface ─────────────────────────────────────────────────────
with gr.Blocks(title="SkyWay Elite 2.0") as demo:
    
    # Custom JS to inject scanline and set dark mode
    demo.load(None, None, None, js="""() => {
        document.body.classList.add('dark');
        const mainPanel = document.getElementById('main-panel');
        if (mainPanel) {
            const scanline = document.createElement('div');
            scanline.className = 'scanline';
            mainPanel.appendChild(scanline);
        }
    }""")
    
    with gr.Column(elem_id="main-panel"):
        
        # Header
        with gr.Row(elem_id="header-area"):
            gr.HTML('<div id="brand-text"><h1>SKYWAY ELITE</h1></div>')
            gr.HTML('<div class="status-badge">● SYSTEM_SECURE</div>')
        
        # Navigation
        with gr.Row(elem_id="nav-pills"):
            btn_search = gr.Button("SEARCH_VOYAGE", elem_classes=["nav-btn"])
            btn_booking = gr.Button("SYNC_ID", elem_classes=["nav-btn"])
            btn_status = gr.Button("TRACK_VECTOR", elem_classes=["nav-btn"])
        
        # Chatbot (Gradio 6 compatibility: remove 'type' and use list-of-lists)
        chatbot = gr.Chatbot(
            value=[[None, WELCOME_MD]],
            elem_id="chatbot-window",
            show_label=False
        )
        
        # Input Area
        with gr.Row(elem_id="input-container"):
            msg_input = gr.Textbox(
                placeholder="INPUT COMMAND...",
                show_label=False,
                scale=8,
                elem_id="msg-box"
            )
            send_btn = gr.Button("EXECUTE", elem_id="send-btn", scale=2)

        # Event Listeners
        send_btn.click(respond, [msg_input, chatbot], [chatbot, msg_input])
        msg_input.submit(respond, [msg_input, chatbot], [chatbot, msg_input])
        
        # Quick Actions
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
        css=CSS
    )
