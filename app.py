from flask import Flask, render_template, request, redirect, url_for, flash
from forms import ContactForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'

@app.route('/')
def index():
    return render_template('index.html', active='home')

@app.route('/about')
def about():
    return render_template('about.html', active='about')

@app.route('/projects')
def projects():
    projects_list = [
        {
            'title': '项目一',
            'description': '这是我的第一个项目描述。在这里详细介绍项目的背景、使用的技术和成果。',
            'link': 'https://github.com/yourusername/project1'
        },
        {
            'title': '项目二',
            'description': '这是我的第二个项目描述。在这里详细介绍项目的背景、使用的技术和成果。',
            'link': 'https://github.com/yourusername/project2'
        },
        {
            'title': '项目三',
            'description': '这是我的第三个项目描述。在这里详细介绍项目的背景、使用的技术和成果。',
            'link': 'https://github.com/yourusername/project3'
        }
    ]
    return render_template('projects.html', projects=projects_list, active='projects')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        # 这里可以添加发送邮件的逻辑
        flash('感谢您的留言！我会尽快回复。', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', form=form, active='contact')

if __name__ == '__main__':
    app.run(debug=True)