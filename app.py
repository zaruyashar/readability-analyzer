from flask import Flask, request, render_template
import ctypes
import os
import sys

app = Flask(__name__)

# C library
basedir = os.path.abspath(os.path.dirname(__file__))

if os.name == 'nt':
    # Windows
    lib_path = os.path.join(basedir, "readability.dll")
else:
    # Linux (PythonAnywhere)
    lib_path = os.path.join(basedir, "libreadability.so")

# For debugging
print(f"DEBUG: C Library Path: {lib_path}")

try:
    c_lib = ctypes.CDLL(lib_path)
    c_lib.calculate_grade_level.argtypes = [ctypes.c_char_p]
    c_lib.calculate_grade_level.restype = ctypes.c_int

except OSError as e:
    print(f"CRITICAL ERROR: Could not load library at {lib_path}. Detail: {e}")
    sys.exit(1)

def get_grade_from_c(text):
    return c_lib.calculate_grade_level(text.encode('utf-8'))


@app.route("/", methods=["GET", "POST"])
def home():
    result_text = None
    result_class = "hidden"
    
    if request.method == "POST":
        user_text = request.form.get("user_text", "")
        if user_text.strip():
            grade = get_grade_from_c(user_text)
            
            if grade < 1:
                result_text = "Reading Level: Before Grade 1 (Very Easy)"
                result_class = "success"
            elif grade >= 16:
                result_text = "Reading Level: Grade 16+ (Complex/Academic)"
                result_class = "danger"
            else:
                result_text = f"Reading Level: Grade {grade}"
                result_class = "primary"

    
    return render_template("index.html", result_text=result_text, result_class=result_class)

if __name__ == "__main__":
    app.run(debug=True)

