from peewee import *
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

database = SqliteDatabase('carsweb.db')


class BaseModel(Model):
    class Meta:
        database = database


class Car(BaseModel):
    carname = CharField()
    carbrand = CharField()
    carmodel = CharField()
    carprice = CharField()


database.connect()
database.create_tables([Car])

appType = "Flask"


@app.route('/')
def index():
    return render_template('index.html', appType=appType)


@app.route('/createcar', methods=['GET'])
def createcar():
    return render_template('createcar.html', appType=appType)


@app.route('/createcarsave', methods=['POST'])
def createcarsave():
    carname = request.form['carName']
    carbrand = request.form['carBrand']
    carmodel = request.form['carModel']
    carprice = request.form['carPrice']

    Car.create(
        carname=carname,
        carbrand=carbrand,
        carmodel=carmodel,
        carprice=carprice
    )

    return redirect(url_for('readcar'))


@app.route('/readcar')
def readcar():
    rows = Car.select()
    return render_template('readcar.html', appType=appType, rows=rows)


@app.route('/updatecar/<id>')
def updatecar(id):
    row = Car.get_by_id(id)
    return render_template('updatecar.html', appType=appType, row=row)


@app.route('/updatecarsave', methods=['POST'])
def updatecarsave():
    id = request.form['id']
    carname = request.form['carName']
    carbrand = request.form['carBrand']
    carmodel = request.form['carModel']
    carprice = request.form['carPrice']

    car = Car.get_by_id(id)
    car.carname = carname
    car.carbrand = carbrand
    car.carmodel = carmodel
    car.carprice = carprice
    car.save()

    return redirect(url_for('readcar'))


@app.route('/delete', methods=['GET'])
def delete():
    return render_template('deletecar.html', appType=appType)


@app.route('/deletecarsave', methods=['POST'])
def deletecarsave():
    carname = request.form['carName']
    Car.delete().where(Car.carname == carname).execute()
    return redirect(url_for('readcar'))


@app.route('/searchcar', methods=['GET'])
def searchcar():
    keyword = request.args.get('keyword', '')
    if keyword:
        results = Car.select().where(
            (Car.carname.contains(keyword)) |
            (Car.carbrand.contains(keyword)) |
            (Car.carmodel.contains(keyword))
        )
    else:
        results = None

    return render_template(
        'searchcar.html',
        appType=appType,
        results=results,
        keyword=keyword
    )


@app.route('/help')
def help():
    return render_template('index.html', appType=appType)


if __name__ == '__main__':
    app.run(debug=True, port=5000)