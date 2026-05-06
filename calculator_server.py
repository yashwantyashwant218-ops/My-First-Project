from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlencode, urlparse

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Yashwant's Calculator</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #000;
            color: #fff;
            margin: 0;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
            overflow: hidden;
        }}

        body::before {{
            content: "{math_formulas}";
            position: absolute;
            inset: 0;
            color: rgba(255, 255, 255, 0.3);
            font-size: 6vw;
            white-space: pre-wrap;
            text-align: center;
            display: flex;
            align-items: center;
            justify-content: center;
            line-height: 2;
            transform: rotate(-12deg);
            pointer-events: none;
            z-index: 0;
            background: repeating-linear-gradient(45deg, transparent, transparent 20px, rgba(255,255,255,0.02) 20px, rgba(255,255,255,0.02) 40px);
        }}

        .calculator {{
            width: min(420px, calc(100% - 2rem));
            padding: 2rem;
            background: rgba(17, 17, 17, 0.95);
            border: 1px solid #444;
            border-radius: 16px;
            box-shadow: 0 0 40px rgba(255, 255, 255, 0.05);
            position: relative;
            z-index: 1;
        }}

        .calculator h1 {{
            margin-top: 0;
            margin-bottom: 1.25rem;
            font-size: 2rem;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            font-weight: 900;
            color: #fff;
            text-shadow: 0 0 15px rgba(255, 255, 255, 0.25);
        }}

        .rainbow {{
            display: inline-block;
            background: linear-gradient(90deg, #ff3b3b, #ffb93b, #3bff8f, #3bd7ff, #af3bff, #ff3b3b);
            background-size: 400% 400%;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: breathe 4s ease-in-out infinite, rainbow 6s linear infinite;
        }}

        @keyframes breathe {{
            0%, 100% {{ transform: scale(1); }}
            50% {{ transform: scale(1.05); }}
        }}

        @keyframes rainbow {{
            0% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
            100% {{ background-position: 0% 50%; }}
        }}

        label {{
            display: block;
            margin-bottom: 0.35rem;
            font-size: 0.95rem;
            color: #fff;
            font-weight: 700;
        }}

        input, select {{
            width: 100%;
            margin: 0.4rem 0 1rem;
            padding: 0.85rem 1rem;
            font-size: 1rem;
            border-radius: 10px;
            border: 1px solid #fff;
            background: #000;
            color: #fff;
            font-weight: 700;
        }}

        input::placeholder, select {{
            color: #bbb;
        }}

        input:focus, select:focus {{
            outline: 2px solid #fff;
            outline-offset: 2px;
        }}

        button {{
            width: 100%;
            margin: 0.4rem 0 1rem;
            padding: 0.85rem 1rem;
            font-size: 1rem;
            border-radius: 10px;
            border: 1px solid #fff;
            background: #fff;
            color: #000;
            cursor: pointer;
            font-weight: 800;
            box-shadow: 0 6px 0 #000;
            transition: transform 0.15s ease, box-shadow 0.15s ease, background 0.2s ease, color 0.2s ease;
        }}

        button:hover {{
            background: #ddd;
            color: #000;
            transform: translateY(-2px);
            box-shadow: 0 12px 0 rgba(0, 0, 0, 0.2);
        }}

        button:active {{
            transform: translateY(1px);
            box-shadow: 0 4px 0 #000;
        }}

        .result {{
            margin-top: 1rem;
            padding: 1rem;
            border-radius: 12px;
            background: #fff;
            color: #000;
            border: 1px solid #fff;
        }}

        .result strong {{
            color: #000;
        }}
    </style>
</head>
<body>
    <div class="calculator">
        <h1 class="rainbow">Yashwant's Calculator</h1>
        <form method="POST">
            <label>First number</label>
            <input name="num1" type="text" placeholder="Enter first number" value="{num1}" required>
            <label>Second number</label>
            <input name="num2" type="text" placeholder="Enter second number" value="{num2}" required>
            <label>Operator</label>
            <select name="operator">
                <option value="+"{plus_selected}>Addition (+)</option>
                <option value="-"{minus_selected}>Subtraction (-)</option>
                <option value="*"{multiply_selected}>Multiplication (*)</option>
                <option value="/"{divide_selected}>Division (/)</option>
            </select>
            <button type="submit">Calculate</button>
        </form>
        {result_block}
    </div>
</body>
</html>
"""

class CalculatorHandler(BaseHTTPRequestHandler):
    def _send_html(self, html_content: str) -> None:
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.end_headers()
        self.wfile.write(html_content.encode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)

        num1 = params.get("num1", [""])[0]
        num2 = params.get("num2", [""])[0]
        operator = params.get("operator", ["+"])[0]
        result_text = params.get("result", [""])[0]
        error_text = params.get("error", [""])[0]

        if error_text:
            result_block = f"<div class=\"result\" style=\"color: #990000;\"><strong>{error_text}</strong></div>"
        elif result_text:
            result_block = f"<div class=\"result\"><strong>Result:</strong> {result_text}</div>"
        else:
            result_block = ""

        self._send_html(PAGE.format(
            num1=num1,
            num2=num2,
            plus_selected=" selected" if operator == "+" else "",
            minus_selected=" selected" if operator == "-" else "",
            multiply_selected=" selected" if operator == "*" else "",
            divide_selected=" selected" if operator == "/" else "",
            result_block=result_block,
            math_formulas="E = mc²        a² + b² = c²        ∫ x dx = x²/2\\nπ ≈ 3.14159        Σ n²        √2\\nf(x)=x²        lim x→0 (sin x)/x        e iπ + 1 = 0\\nE = mc²        a² + b² = c²        ∫ x dx = x²/2\\nπ ≈ 3.14159        Σ n²        √2",
        ))

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        data = parse_qs(body)

        num1_raw = data.get("num1", [""])[0]
        num2_raw = data.get("num2", [""])[0]
        operator = data.get("operator", ["+"])[0]

        result_text = ""
        error_text = None

        try:
            num1 = float(num1_raw)
            num2 = float(num2_raw)
        except ValueError:
            error_text = "Please enter valid numeric values."
        else:
            if operator == "+":
                result_text = str(num1 + num2)
            elif operator == "-":
                result_text = str(num1 - num2)
            elif operator == "*":
                result_text = str(num1 * num2)
            elif operator == "/":
                if num2 == 0:
                    error_text = "Error: Division by zero is not allowed."
                else:
                    result_text = str(num1 / num2)
            else:
                error_text = "Invalid operator selected."

        query_params = {
            "num1": num1_raw,
            "num2": num2_raw,
            "operator": operator,
        }

        if error_text:
            query_params["error"] = error_text
        else:
            query_params["result"] = result_text

        redirect_location = f"/?{urlencode(query_params)}"
        self.send_response(303)
        self.send_header("Location", redirect_location)
        self.end_headers()


def run_server(host: str = "localhost", port: int = 8000) -> None:
    server_address = (host, port)
    httpd = HTTPServer(server_address, CalculatorHandler)
    print(f"Calculator available at http://{host}:{port}")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()
