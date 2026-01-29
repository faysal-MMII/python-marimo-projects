import marimo

__generated_with = "0.19.6"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    mo.md("# 🌐 API Explorer")
    return (mo,)


@app.cell
def _():
    import requests
    import json
    return json, requests


@app.cell
def _(mo):
    url_input = mo.ui.text(
        placeholder="Enter API URL",
        label="API Endpoint",
        value="https://jsonplaceholder.typicode.com/posts/1"
    )
    url_input
    return (url_input,)


@app.cell
def _(mo):
    method_select = mo.ui.dropdown(
        options=["GET", "POST", "PUT", "DELETE", "PATCH"],
        value="GET",
        label="HTTP Method"
    )
    method_select
    return (method_select,)


@app.cell
def _(mo):
    headers_input = mo.ui.text_area(
        placeholder='{"Content-Type": "application/json"}',
        label="Headers (JSON format)",
        value='{"Content-Type": "application/json"}'
    )
    headers_input
    return (headers_input,)


@app.cell
def _(mo):
    body_input = mo.ui.text_area(
        placeholder='{"key": "value"}',
        label="Request Body (JSON)",
        value='{"title": "Test", "body": "Content", "userId": 1}'
    )
    body_input
    return (body_input,)


@app.cell
def _(mo):
    send_button = mo.ui.button(label="🚀 Send Request")
    send_button
    return (send_button,)


@app.cell
def _(
    body_input,
    headers_input,
    json,
    method_select,
    requests,
    send_button,
    url_input,
):
    if send_button.value:
        try:
            url = url_input.value
            method = method_select.value
        
            try:
                headers = json.loads(headers_input.value) if headers_input.value else {}
            except:
                headers = {}
        
            try:
                body = json.loads(body_input.value) if body_input.value else None
            except:
                body = None
        
            if method == "GET":
                response = requests.get(url, headers=headers)
            elif method == "POST":
                response = requests.post(url, headers=headers, json=body)
            elif method == "PUT":
                response = requests.put(url, headers=headers, json=body)
            elif method == "DELETE":
                response = requests.delete(url, headers=headers)
            elif method == "PATCH":
                response = requests.patch(url, headers=headers, json=body)
        
            status_code = response.status_code
            response_time = response.elapsed.total_seconds()
            response_headers = dict(response.headers)
        
            try:
                response_json = response.json()
            except:
                response_json = response.text
        
        except Exception as e:
            status_code = None
            response_time = None
            response_headers = {}
            response_json = str(e)
    else:
        status_code = None
        response_time = None
        response_headers = {}
        response_json = None
    return response_headers, response_json, response_time, status_code


@app.cell
def _(mo, response_time, status_code):
    if status_code:
        status_color = "green" if 200 <= status_code < 300 else "red" if status_code >= 400 else "orange"
        mo.md(f"## Status: <span style='color:{status_color}'>{status_code}</span> | ⏱️ {response_time:.3f}s")
    else:
        mo.md("")
    return


@app.cell
def _(mo, response_headers):
    if response_headers:
        mo.ui.table(
            data=[{"Header": k, "Value": v} for k, v in response_headers.items()],
            label="Response Headers"
        )
    else:
        mo.md("")
    return


@app.cell
def _(mo, response_json):
    if response_json is not None:
        mo.md("## Response Body")
        if isinstance(response_json, (dict, list)):
            mo.json(response_json)
        else:
            mo.md(f"```\n{response_json}\n```")
    else:
        mo.md("")
    return


@app.cell
def _(mo):
    mo.md("""
    ## 🎯 Quick Test APIs

    - **JSONPlaceholder:** `https://jsonplaceholder.typicode.com/posts/1`
    - **GitHub User:** `https://api.github.com/users/faysal-MMII`
    - **Cat Facts:** `https://catfact.ninja/fact`
    - **Random User:** `https://randomuser.me/api/`
    - **Dog Image:** `https://dog.ceo/api/breeds/image/random`
    """)
    return


if __name__ == "__main__":
    app.run()
