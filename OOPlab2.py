from pyfiglet import Figlet #ASCII by frewkassss555
from rich.console import Console
from rich.text import Text

console = Console()

fig = Figlet(font='doom', width=200)

by = fig.renderText('by').splitlines()
name = fig.renderText('frewkassss555').splitlines()

height = max(len(by), len(name))

by += [''] * (height - len(by))
name += [''] * (height - len(name))

console.print()

for left, right in zip(by, name):
    line = Text()
    line.append(left, style="bold white")
    line.append("  ")
    line.append(right, style="bold bright_magenta")
    console.print(line)

console.print()

class Engine:
    def __init__(self,brand,horsepower,fuel_tank):
        self.brand=brand
        self.horsepower=horsepower
        self.fuel_tank=fuel_tank
    def start(self):
        if self.fuel_tank.consume(5):
            return 'Двигатель запущен'
        return 'Не хватает'
    
class Wheels:
    def __init__(self,count,size):
        self.count=count
        self.size=size
    def show_info(self):
        return f'{self.count}: {self.size} '

class Navigation:
    def __init__(self,location,destination):
        self.location=location
        self.destination=destination
    def navigate(self):
        distance=self.destination-self.location
        return f'Расстояние до точки {distance} м'

class FuelTank:
    def __init__(self,fuel):
        self.fuel=fuel

    def consume(self,amount):
        if self.fuel>=amount:
            self.fuel-=amount
            return True
        return False

    def refuel(self,amount):
        if amount<=0:
            return 'Нету топлива'
        else:
            self.fuel+=amount
            return 'Топливо успешно пополнено'

class Car:
    def __init__(self,brand,wheels,engine,navigation):
        self.wheels=wheels
        self.engine=engine
        self.brand=brand
        self.navigation=navigation

    def replace(self,new_engine):
        self.engine=new_engine
        return 'Двигатель успешно заменён'
    
    def show_info(self):
        print('Информация')
        print(f'Марка:{self.brand}')
        print(f'Двигатель: {self.engine.brand}')
        print(f'Лошадиные силы: {self.engine.horsepower}')
        print(f'Информация о колёсах: {self.wheels.count}')
        print(self.wheels.show_info())
        print(self.engine.start())
        print(self.navigation.navigate())

    def refuel_car(self,amount):
        return self.engine.refueltank(amount)

tank = FuelTank(20)

engine = Engine('BMW', 340, tank)

wheels = Wheels(4, 18)

navigation = Navigation(100, 500)

car = Car('BMW', wheels, engine, navigation)

print(car.engine.brand)
print(car.engine.horsepower)

print(car.engine.fuel_tank.fuel)

print(car.wheels.count)
print(car.wheels.size)

print(car.navigation.location)
print(car.navigation.destination)

print(car.engine.start())

print('Топливо после запуска:', tank.fuel)

print(car.engine.start())

print('Топливо после второго запуска:', tank.fuel)

print(car.engine is engine)
print(car.engine.fuel_tank is tank)
print(car.wheels is wheels)
print(car.navigation is navigation)

new_tank = FuelTank(50)
new_engine = Engine('Mercedes', 450, new_tank)

car.replace(new_engine)

print(car.engine.brand)
print(car.engine.horsepower)
print(car.engine.fuel_tank.fuel)

print(car.navigation.navigate())
print(car.wheels.show_info())

    

 