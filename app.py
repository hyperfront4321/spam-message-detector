import os
from flask import Flask, render_template, request
from spam_classifier import load_model, predict_one
BASE=os.path.dirname(os.path.abspath(__file__))
app=Flask(__name__,template_folder=os.path.join(BASE,"templates"),static_folder=os.path.join(BASE,"static"))
model=load_model(os.path.join(BASE,"spam_model.json"))
@app.route("/",methods=["GET","POST"])
def home():
    message=""; result=None; details=None; error=None
    if request.method=="POST":
        message=request.form.get("message","").strip()
        if not message: error="Please enter a message first."
        elif len(message)>2000: error="Please keep your message under 2,000 characters."
        else:
            prediction=predict_one(model,message)
            result="SPAM" if prediction=="spam" else "NOT SPAM"
            details=("This message contains patterns commonly found in spam." if prediction=="spam"
                     else "This message looks more like an ordinary message.")
    return render_template("index.html",message=message,result=result,details=details,error=error)
if __name__=="__main__":
    app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)),debug=False)
