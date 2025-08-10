import subprocess
import os
import tempfile
from fastapi import FastAPI, Request, Response
from mangum import Mangum

app = FastAPI()

@app.post("/convert")
async def convert_to_pdf(request: Request):
    data = await request.json()
    latex_code = data.get("latex")

    if not latex_code:
        return {"error": "Missing 'latex' in request body"}

    with tempfile.TemporaryDirectory() as tmpdir:
        tex_path = os.path.join(tmpdir, "document.tex")
        with open(tex_path, "w") as f:
            f.write(latex_code)

        try:
            subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "document.tex"],
                cwd=tmpdir,
                check=True,
                capture_output=True
            )
            pdf_path = os.path.join(tmpdir, "document.pdf")
            if os.path.exists(pdf_path):
                with open(pdf_path, "rb") as pdf_file:
                    pdf_bytes = pdf_file.read()
                return Response(content=pdf_bytes, media_type="application/pdf")
            else:
                return {"error": "PDF not generated"}
        except subprocess.CalledProcessError as e:
            return {"error": e.stderr.decode("utf-8")}

handler = Mangum(app)
