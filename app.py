from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd
import os

app = Flask(__name__)
app.secret_key = 'excel-comparator-secret'
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file1 = request.files.get('file1')
        file2 = request.files.get('file2')
        if not file1 or not file2:
            flash('Please upload both Excel files.')
            return redirect(url_for('index'))
        path1 = os.path.join(UPLOAD_FOLDER, file1.filename)
        path2 = os.path.join(UPLOAD_FOLDER, file2.filename)
        file1.save(path1)
        file2.save(path2)
        # Load files and get columns for key selection
        df1 = pd.read_excel(path1)
        df2 = pd.read_excel(path2)
        columns = list(set(df1.columns) & set(df2.columns))
        return render_template('select_key.html', columns=columns, file1=file1.filename, file2=file2.filename)
    return render_template('index.html')

@app.route('/compare', methods=['POST'])
def compare():
    file1 = request.form.get('file1')
    file2 = request.form.get('file2')
    keys = request.form.getlist('keys')
    path1 = os.path.join(UPLOAD_FOLDER, file1)
    path2 = os.path.join(UPLOAD_FOLDER, file2)
    df1 = pd.read_excel(path1)
    df2 = pd.read_excel(path2)
    if not keys:
        flash('Please select at least one column as primary key.')
        return redirect(url_for('index'))
    key = keys if len(keys) > 1 else keys[0]
    # Merge and compare
    df1['__key__'] = df1[key].astype(str).agg('-'.join, axis=1) if isinstance(key, list) else df1[key].astype(str)
    df2['__key__'] = df2[key].astype(str).agg('-'.join, axis=1) if isinstance(key, list) else df2[key].astype(str)
    merged = pd.merge(df1, df2, on='__key__', how='outer', suffixes=('_file1', '_file2'), indicator=True)
    diff = merged[merged['_merge'] != 'both']
    return render_template('result.html', diff=diff.to_dict(orient='records'), keys=keys)

if __name__ == '__main__':
    app.run(debug=True)

