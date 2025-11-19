from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from ursina.shaders import lit_with_shadows_shader

app = Ursina(borderless=False)
random.seed(0) #para eventos ranvdom reproducibles
window.size = (1280, 720)
Entity.default_shader = lit_with_shadows_shader #aplicar el shader que se acaba de importar

player = FirstPersonController() #definir el controlador de primera persona

class Cubo(Entity): #definir una clase Cubo que hereda de Entity
    def __init__(self, position=(0,0,0)): #inicializador de la clase Cubo
        super().__init__( #llamar al inicializador de la clase padre Entity
            parent=scene, #establecer el padre como la escena
            position=position, #establecer la posición del cubo
            model='cube', #establecer el modelo del cubo
            texture='white_cube', #establecer la textura del cubo
            color=color.white, #establecer el color del cubo
            scale=(1,1), #establecer la escala del cubo
            origin_y=-.5, #establecer el origen del cubo en el eje y
            collider='box' #establecer el colisionador del cubo como una caja
        )

player.position = (0,2,0) #establecer la posición inicial del jugador
Cubo(position=(0,1,0))

def input(key):
    if key == 'escape':
        quit() #salir del juego al presionar escape

for z in range(30):
    cubo= Cubo(position=(random.randint(1,5),1,z)) #crear cubos en posiciones aleatorias a lo largo del eje z
    if z == 29:
        cubo.texture='brick' #cambiar la textura del último cubo a ladrillo

ground = Entity(model= 'plane', collider='box', scale=64, texture='grass', texture_scale=(10,300), color=color.green) #crear el suelo
ground.position= Vec3(0,-20,0)

def update():
    if(player.position.y <=-10):
        player.position=Vec3(0,10,0)

Sky()
app.run()