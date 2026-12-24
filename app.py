from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from services.gemini_service import ask_guardian

app = Flask(__name__)
CORS(app)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Guardian AI</title>
<style>
body{font-family:Arial;max-width:800px;margin:40px auto}
#chat{border:1px solid #ccc;height:400px;overflow:auto;padding:10px}
input{width:80%;padding:10px}
button{padding:10px}
</style>
</head>
<body>

<h2>Guardian AI</h2>

<div id="chat"></div>

<br>

<input id="msg" placeholder="Ask Guardian AI...">
<button onclick="send()">Send</button>

<script>
async function send(){
    const message=document.getElementById("msg").value;

    const chat=document.getElementById("chat");
    chat.innerHTML += "<p><b>You:</b> "+message+"</p>";

    const res=await fetch("/chat",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({
            message:message
        })
    });

    const data=await res.json();

    chat.innerHTML += "<p><b>Guardian AI:</b> "+data.reply+"</p>";

    document.getElementById("msg").value="";
    chat.scrollTop=chat.scrollHeight;
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data=request.get_json()
    reply=ask_guardian(data["message"])
    return jsonify({"reply":reply})

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)