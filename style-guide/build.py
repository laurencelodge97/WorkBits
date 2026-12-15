"""Builds starter.html from src/starter.template.html by inlining the VIVO logo mask as a data URI."""
import base64, pathlib
root = pathlib.Path(__file__).parent
logo = "data:image/png;base64," + base64.b64encode((root / "assets" / "vivo-logo-mask.png").read_bytes()).decode()
html = (root / "src" / "starter.template.html").read_text(encoding="utf-8").replace("/*LOGO*/", logo)
(root / "starter.html").write_text(html, encoding="utf-8")
print("built", len(html) // 1024, "KB")
