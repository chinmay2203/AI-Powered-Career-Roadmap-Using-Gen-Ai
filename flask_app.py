from google import genai
from flask import Flask, render_template, request

client = genai.Client(api_key="AIzaSyDVnA5cDJe_2CXtl4EXqs8Fd-7iBRu2dm0")

app = Flask(__name__)

@app.route("/",methods=["GET","POST"])
def roadmap_career():
    if request.method == "GET":
        return render_template("form.html")
    elif request.method == "POST":
        user_current_skill= request.form["user_current_skill"]
        goals= request.form["goals"]
        time=request.form["time"]
        prompt = f"Generate a roadmap for carrer {user_current_skill} {goals} {time} Strictly respond in HTML only Do not give any more info or content"
        response = client.models.generate_content(
        model="gemini-2.5-flash", contents=prompt
    )

    #print(response.text)
    return render_template("result.html",roadmap=response.text)

if __name__ == "__main__":
    app.run(debug=True)