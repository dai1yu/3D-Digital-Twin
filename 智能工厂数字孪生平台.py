"""智能工厂数字孪生平台 —— 桌面版启动器

开发运行:  python desktop.py
打包 exe:  pyinstaller build_win.spec   (见同目录 spec 文件)

要点:
1. Streamlit 运行在本进程的守护线程里，不依赖外部 python 解释器，因此可以打包成 exe。
2. 运行时把页面里 CDN 的 three.js 替换成内嵌的 data: URL，断网也能渲染 3D。
3. 等本地端口就绪后再让窗口加载，避免白屏。
"""

import base64
import os
import socket
import sys
import tempfile
import threading
import time

APP_FILE = "智能工厂数字孪生平台.py"
CDN_THREE = "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"
CDN_ORBIT = (
    "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/controls/OrbitControls.js"
)
START_PORT = 8501
PORT_SPAN = 20
WINDOW_TITLE = "智能工厂 - 数字孪生平台"

server_error = None


def runtime_dir():
    """打包后资源在 sys._MEIPASS；源码运行时在当前目录。"""
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        return meipass
    return os.path.dirname(os.path.abspath(__file__))


def redirect_streams():
    """--noconsole 打包后 stdout/stderr 是 None，很多库写入会崩，统一落到日志文件。"""
    if sys.stdout is not None and sys.stderr is not None:
        return
    log_path = os.path.join(tempfile.gettempdir(), "digital_twin_app.log")
    handle = open(log_path, "w", encoding="utf-8", buffering=1)
    sys.stdout = handle
    sys.stderr = handle


def _data_uri(filename):
    path = os.path.join(runtime_dir(), "web", filename)
    with open(path, "rb") as f:
        payload = base64.b64encode(f.read()).decode("ascii")
    return "data:text/javascript;base64," + payload


def build_script():
    """生成离线版脚本副本：把 three.js / OrbitControls 的 CDN 地址换成内嵌数据。"""
    source_path = os.path.join(runtime_dir(), APP_FILE)
    with open(source_path, "r", encoding="utf-8") as f:
        source = f.read()

    if CDN_THREE in source:
        source = source.replace(CDN_THREE, _data_uri("three.module.min.js"))
    if CDN_ORBIT in source:
        source = source.replace(CDN_ORBIT, _data_uri("OrbitControls.js"))

    out_dir = os.path.join(tempfile.gettempdir(), "digital_twin_runtime")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "app_runtime.py")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(source)
    return out_path


def pick_port():
    for port in range(START_PORT, START_PORT + PORT_SPAN):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    return START_PORT


def start_streamlit(script_path, port):
    """在守护线程里跑 streamlit 服务。"""
    global server_error

    # streamlit 在启动时会安装信号处理器，非主线程下会抛 ValueError，这里降级处理。
    import signal

    _raw_signal = signal.signal

    def _safe_signal(sig, handler):
        try:
            return _raw_signal(sig, handler)
        except ValueError:
            return None

    signal.signal = _safe_signal

    from streamlit.web import bootstrap

    flags = {
        "server.port": port,
        "server.address": "127.0.0.1",
        "server.headless": True,
        "server.fileWatcherType": "none",
        "browser.gatherUsageStats": False,
        "global.developmentMode": False,
    }

    def _run():
        global server_error
        try:
            bootstrap.load_config_options(flags)
            bootstrap.run(script_path, False, [], flags)
        except Exception as exc:  # 服务起不来时把原因留给界面显示
            server_error = "{}: {}".format(type(exc).__name__, exc)
            try:
                import traceback

                traceback.print_exc()
            except Exception:
                pass

    thread = threading.Thread(target=_run, name="streamlit-server", daemon=True)
    thread.start()
    return thread


def port_ready(port, timeout=0.4):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=timeout):
            return True
    except OSError:
        return False


def main():
    redirect_streams()

    from PyQt6.QtCore import Qt, QTimer, QUrl
    from PyQt6.QtGui import QFont
    from PyQt6.QtWebEngineWidgets import QWebEngineView
    from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow

    port = pick_port()
    script_path = build_script()
    start_streamlit(script_path, port)

    app = QApplication(sys.argv)
    app.setApplicationName(WINDOW_TITLE)

    class MainWindow(QMainWindow):
        PAGE_HEIGHT = 1000  # 页面里 components.html 用的固定高度（CSS px）

        def __init__(self):
            super().__init__()
            self.setWindowTitle(WINDOW_TITLE)
            self.resize(1400, 880)
            self.setStyleSheet("background:#06121b;")

            self.view = QWebEngineView()
            self.view.setStyleSheet("background:#06121b;")
            self.setCentralWidget(self.view)

            # 启动中的暗色占位页，避免白屏闪烁
            self.view.setHtml(
                "<body style='margin:0;height:100vh;display:flex;align-items:center;"
                "justify-content:center;background:#06121b;color:#16d9df;"
                "font-family:\"Microsoft YaHei\",sans-serif;letter-spacing:2px'>"
                "正在启动数字孪生平台…</body>"
            )

            self.url = "http://127.0.0.1:{}".format(port)
            self.elapsed = 0.0
            self.timer = QTimer(self)
            self.timer.timeout.connect(self.poll)
            self.timer.start(400)

            self.view.loadFinished.connect(self.on_loaded)

        def on_loaded(self, ok):
            self.fit_zoom()

        def fit_zoom(self):
            """页面按 1000px 高、1400px 宽设计，窗口放不下时整体等比缩小，避免被裁。"""
            override = os.environ.get("TWIN_ZOOM")
            if override:
                try:
                    self.view.setZoomFactor(float(override))
                    return
                except ValueError:
                    pass
            h = max(self.view.height(), 200)
            w = max(self.view.width(), 200)
            zoom = min(1.0, (h - 6) / self.PAGE_HEIGHT, (w - 6) / 1420.0)
            self.view.setZoomFactor(max(0.5, zoom))

        def resizeEvent(self, event):
            super().resizeEvent(event)
            QTimer.singleShot(0, self.fit_zoom)

        def poll(self):
            self.elapsed += 0.4
            if port_ready(port):
                self.timer.stop()
                self.view.setUrl(QUrl(self.url))
            elif server_error:
                self.timer.stop()
                self.view.setHtml(
                    "<body style='margin:0;height:100vh;display:flex;align-items:center;"
                    "justify-content:center;background:#06121b;color:#ff8080;"
                    "font-family:\"Microsoft YaHei\",sans-serif;padding:40px;text-align:center'>"
                    "<div>启动失败<br><br>{}</div></body>".format(
                        server_error.replace("<", "&lt;").replace(">", "&gt;")
                    )
                )
            elif self.elapsed > 90:
                self.timer.stop()

        def closeEvent(self, event):
            # 同进程内服务随主进程一起结束，直接退出避免残留线程
            os._exit(0)

    win = MainWindow()
    win.showMaximized()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
