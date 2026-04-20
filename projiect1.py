from flask import Flask,request,jsonify

app = Flask(__name__)

@app.route("/indenx")
def indenx():
    # 直接在url上的请求是get请求。
    age = request.args.get("age")
    return jsonify({"status": True, "data":"abcded"})
@app.route("/indeny")
def indeny():
    return '失败'

@app.route('/user/<username>')
def show_user(username):  # 这个参数名必须和路由中的 `<username>` 一致
    return f"<h2>用户：{username} 的个人主页</h2>"
if __name__ == '__main__':
    app.run()