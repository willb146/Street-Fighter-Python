import pygame
import time

pygame.init()

#Needed for framerate#

clock = pygame.time.Clock()

#create game window#
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600

Back_Out = False

P1_EASY = False
P1_MEDIUM = False
P1_HARD = False

P2_EASY = False
P2_MEDIUM = False
P2_HARD = False

P1_DIFF = [P1_EASY, P1_MEDIUM, P1_HARD]
P2_DIFF = [P2_EASY, P2_MEDIUM, P2_HARD]

#colours#
Black = (0,0,0)
White = (250,250,250)

#Creation of window#

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Menu")

#Load button images#

start_image = pygame.image.load('IMAGES/Start1.png').convert_alpha()
start_image_down = pygame.image.load('IMAGES/Start5.png').convert_alpha()

setting_image = pygame.image.load('IMAGES/Settings1.png').convert_alpha()
setting_image_down = pygame.image.load('IMAGES/Settings5.png').convert_alpha()

quit_image = pygame.image.load('IMAGES/Quit1.png').convert_alpha()
quit_image_down = pygame.image.load('IMAGES/Quit5.png').convert_alpha()

back_image = pygame.image.load('IMAGES/Back1.png').convert_alpha()
back_image_down = pygame.image.load('IMAGES/Back5.png').convert_alpha()

pause_image = pygame.image.load('IMAGES/Pause.png').convert_alpha()
pause_image_down = pygame.image.load('IMAGES/Pause.png').convert_alpha()

resume_image = pygame.image.load('IMAGES/Resume_Symbol.png').convert_alpha()
resume_image_down = pygame.image.load('IMAGES/Resume_Symbol.png').convert_alpha()

pause_symbol = pygame.image.load('IMAGES/Pause_Symbol.png').convert_alpha()
pause_symbol = pygame.image.load('IMAGES/Pause_Symbol.png').convert_alpha()

exit_symbol = pygame.image.load('IMAGES/Exit_Symbol.png').convert_alpha()

    # Buttons for Character buffs/Nerfs #

easy_symbol = pygame.image.load('Easy/Easy1.png').convert_alpha()
easy_symbol_down = pygame.image.load('Easy/Easy5.png').convert_alpha()

normal_symbol = pygame.image.load('Normal/Normal1.png').convert_alpha()
normal_symbol_down = pygame.image.load('Normal/Normal5.png').convert_alpha()

hard_symbol = pygame.image.load('Hard/Hard1.png').convert_alpha()
hard_symbol_down = pygame.image.load('Hard/Hard5.png').convert_alpha()


#load background#

bg_image = pygame.image.load("MAPS/Snow_BG.png").convert_alpha()

#load images#

Road_Brawler = pygame.image.load("IMAGES/ROAD-BRAWLERS.png").convert_alpha()

#Scaling for Background#

DEFAULT_IMAGE_SIZE = (1000, 200)

#Checks if the game is starting#

Action = False

#Drawing Background#

def draw_bg(bg_image):
    scaled_bg = pygame.transform.scale(bg_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
    screen.blit(scaled_bg, (0, 0))

#Instansiation of Button class#

class Button():

    def __init__(self, x, y, image, image_down, scale):

        width = image.get_width()
        height = image.get_height()
        self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
        self.image_down = pygame.transform.scale(image_down, (int(width * scale), int(height * scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False

    #Draws and creates hitboxes for every button#
        
    def draw(self):

        action = False

        pos = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()


        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                screen.blit(self.image_down, (self.rect.x, self.rect.y))
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False


        screen.blit(self.image, (self.rect.x, self.rect.y))


        return action


    ###Sprite Variables###                
                
#Finds number of sprites to load#

player1_steps = [[187]]
player2_steps = [[334]]
proj_steps = [[187]]


#Each players sheets#

player1_sheet = pygame.image.load("RYU_SHEET/RYU_FULL_SHEET.png").convert_alpha()
player2_sheet = pygame.image.load("KEN_SHEET/KEN_FULL_SHEET.png").convert_alpha()
proj_sheet = pygame.image.load("RYU_SHEET/RYU_FULL_SHEET.png").convert_alpha()

##Player_1##

#Size makes the sprite larger or smaller#
P1_SIZE = 178
#Scale scales the players sprite#
P1_SCALE = 2.2
#Offset puts the sprites over the hitbox correctly#
P1_OFFSET = [115, 70]
#Length determines the max length of a sprite animation#
    #e.g. what frame it should end on#
P1_LENGTH_MOVE = [10, 22, 33, 38, 52, 57, 113, 80, 107, 166, 125, 134, 139, 152]
#stat,for,back,crouch,jump,punch,crpunch,kick,loaded_kick,loaded_uppercut,crkick,airpunch

#sprite_data#
P1_LENGTH_DATA = [P1_LENGTH_MOVE]
#Data stores all these to put less variables in the fighter class#
P1_DATA = [P1_SIZE, P1_SCALE, P1_OFFSET]

##Player_2##

#Size makes the sprite larger or smaller#
P2_SIZE = 190
#Scale scales the players sprite#
P2_SCALE = 2.2
#Offset puts the sprites over the hitbox correctly#
P2_OFFSET = [110, 80]
#Data stores all these to put less variables in the fighter class#
P2_DATA = [P2_SIZE, P2_SCALE, P2_OFFSET]

P2_LENGTH_MOVE = [10, 22, 33, 38, 52, 58, 96, 68, 80, 158, 108, 114, 123, 167]
P2_LENGTH_DATA = [P2_LENGTH_MOVE]

#Instansiation of Fighter class#    

class Fighter():
    
    def __init__(self, x, y, xsize, ysize, flip, data, sprite_data, sprite_sheet, animation_steps, player, Back_Out):

        self.player = player

        #Sprite Animation Variables#
        #data list#
        self.size = data[0]
        self.image_scale = data[1]
        self.offset = data[2]
        #sprite data list#
        self.length = sprite_data[0]
        
        self.action = 0 #0:idle 1:run_forward 2:run_backward 3:crouch 4:jump 5:attack1 6:attack2 7:hit 8:death
        self.animation_list = self.load_images(sprite_sheet, animation_steps)
        self.frame_index = 0
        self.image = self.animation_list[self.action][self.frame_index]
        self.update_time = pygame.time.get_ticks()

        self.flip = flip
        self.height = 180
        self.rect = pygame.Rect((x, y, xsize, self.height))
        self.colour = (255, 0, 0)
        self.colour_yellow = (255, 255, 0)
        self.colour_black = (0, 0, 0)
        self.colour_blue = (0, 100, 255)

        #Movement Variables#

        self.move = True
        self.y_vel = 0
        self.x_vel = 0
        self.floor_collision = 60

        self.init_pos = 0

        self.timer = False
        self.dash_check = False
        self.init_dash = False

        self.timer_right = False
        self.dash_check_right = False
        self.init_dash_right = False

        self.dash_cooldown = False
            
        self.cap = False
        self.cap_2 = False

        #Attributes#

        self.health = 350
        self.hitbox = True
        self.dash_count = 3
        self.dash_count_p2 = 3
        self.damage = 10

        #Checks difficulty condition#
        
        self.health_up = False
        self.health_down = False

        #Conditions to prevent multiple actions#

        self.attacking = False
        self.crouch_attacking = False
        self.air_attacking = False
        self.p2_attacking = False
        self.grounded = True
        self.crouched = False
        self.crouched_lock = False
        self.standing_lock = False

        #Variables for enemy getting hit#
                
        self.stunned = False
        self.hit_counter = 0

        #Conditions for sprite actions#

        self.check = False
        
        self.running_for = False
        self.running_back = False
        self.jump = False

        self.punch_1 = False
        self.crouch_punch = False
        self.air_punch = False

        self.kick = False
        self.crouch_kick = False
        self.air_kick = False

        self.new = False
        self.loaded_kick = False
        self.loaded_uppercut = False

        self.projectile = False
        self.proj = False

        self.standing = False

        #Types of attacks#

        self.attack_type = 0

        #Checks frames for attacks#

        self.button_time = pygame.time.get_ticks()
        self.current_time = pygame.time.get_ticks()
        self.hit_timer = pygame.time.get_ticks()
        self.hitbox_time = pygame.time.get_ticks()
        self.dash_time = pygame.time.get_ticks()
        self.heal_time = pygame.time.get_ticks()

    def Check_Stat(self, enemy, P1_DIFF, P2_DIFF):

            #Difficulty modifier for player 1#

        if P1_DIFF[0] == True:
            print("easy mode set for player 1")
            self.health_up = True
            self.health_down = False
            self.health = 350

        if P1_DIFF[1] == True:
            print("medium mode set for player 1")
            self.health_up = False
            self.health_down = False
            self.health = 350

        if P1_DIFF[2] == True:
            print("hard mode set for player 1")
            self.health_up = False
            self.health_down = True
            self.health = 350

            #Difficulty modifier for player 2#

        if P2_DIFF[0] == True:
            print("easy mode set for player 2")
            enemy.health_up = True
            enemy.health_down = False
            enemy.health = 350

        if P2_DIFF[1] == True:
            print("medium mode set for player 2")
            enemy.health_up = False
            enemy.health_down = False
            enemy.health = 350

        if P2_DIFF[2] == True:
            print("hard mode set for player 2")
            enemy.health_up = False
            enemy.health_down = True
            enemy.health = 350

        
        P1_DIFF[0] = False
        P1_DIFF[1] = False
        P1_DIFF[2] = False

        P2_DIFF[0] = False
        P2_DIFF[1] = False
        P2_DIFF[2] = False
    

        
    def load_images(self, sprite_sheet, animation_steps):

        if self.player == 1:
            #Extract images from sprite sheet
            animation_list = []
            for y, animation in enumerate(animation_steps[self.action]):
                print("player1 loaded:", animation)
                temp_img_list = []
                for i in range(animation):
                    #292 FOR STATIONARY#
                    temp_img = sprite_sheet.subsurface(i * 292, y * self.size, 200, self.size)
                    temp_img_list.append(pygame.transform.scale(temp_img, (self.size * self.image_scale, self.size * self.image_scale)))
                animation_list.append(temp_img_list)
            return animation_list

        if self.player == 2:
            #Extract images from sprite sheet
            animation_list = []
            for y, animation in enumerate(animation_steps[self.action]):
                print("player2 loaded:", animation)
                temp_img_list = []
                for i in range(0,animation,2):
                    #185 FOR STATIONARY#
                    temp_img = sprite_sheet.subsurface((i * 185) + 50, 20, 200, self.size)
                    temp_img_list.append(pygame.transform.scale(temp_img, (self.size * self.image_scale, self.size * self.image_scale)))
                animation_list.append(temp_img_list)
            return animation_list

    def draw(self, screen):
        img = pygame.transform.flip(self.image, self.flip, False)
        #proj_img = pygame.transform.flip(self.proj_image, self.flip, False)
        #pygame.draw.rect(screen, self.colour, self.rect)

        if self.player == 1:
            if self.flip == True:
                if self.crouched == False:
                    screen.blit(img, (self.rect.x - (20 * self.image_scale), self.rect.y - (55 * self.image_scale)))
                if self.crouched == True:
                    screen.blit(img, (self.rect.x - (25 * self.image_scale), self.rect.y - (75 * self.image_scale)))
            if self.flip == False:
                if self.crouched == False:
                    screen.blit(img, (self.rect.x - (105 * self.image_scale), self.rect.y - (55 * self.image_scale)))
                if self.crouched == True:
                    screen.blit(img, (self.rect.x - (105 * self.image_scale), self.rect.y - (75 * self.image_scale)))

        if self.player == 2:

            if self.flip == True:
                if self.crouched == False:
                    screen.blit(img, (self.rect.x - (35 * self.image_scale), self.rect.y - (65 * self.image_scale)))
                if self.crouched == True:
                    screen.blit(img, (self.rect.x - (35 * self.image_scale), self.rect.y - (85 * self.image_scale)))
            if self.flip == False:
                if self.crouched == False:
                    screen.blit(img, (self.rect.x - (100 * self.image_scale), self.rect.y - (65 * self.image_scale)))
                if self.crouched == True:
                    screen.blit(img, (self.rect.x - (100 * self.image_scale), self.rect.y - (85 * self.image_scale)))            

    def frame_start(self):

        #self.action here states which move should take place
        if self.grounded == True:
            self.action = 0
        if self.running_for == True: 
            self.action = 1
        if self.running_back == True: 
            self.action = 2
        if self.crouched == True:
            self.action = 3
        if self.jump == True:
            self.action = 4
        if self.punch_1 == True:
            self.action = 5
        if self.crouch_punch == True:
            self.action = 6
        if self.kick == True:
            self.action = 7
        if self.loaded_kick == True:
            self.action = 8
        if self.loaded_uppercut == True:
            self.action = 9
        if self.crouch_kick == True:
            self.action = 10
        if self.air_punch == True:
            self.action = 11
        if self.air_kick == True:
            self.action = 12
        if self.proj == True:
            self.action = 13

        #self.frame_index here states which frame should start
        if self.check == False:
            if self.player == 1:
                #forward#
                if self.action == 1:
                    self.frame_index = 11
                    self.check = True
                #backwards#
                if self.action == 2:
                    self.frame_index = 23
                    self.check = True
                #crouch#
                if self.action == 3:
                    self.frame_index = 33
                    self.check = True
                #jump#
                if self.action == 4:
                    self.frame_index = 40
                    self.check = True
                #punch#
                if self.action == 5:
                    self.frame_index = 52
                    self.check = True
                #crouch_punch#
                if self.action == 6:
                    self.frame_index = 109
                    self.check = True
                #kick#
                if self.action == 7:
                    self.frame_index = 73
                    self.check = True
                #loaded_kick
                if self.action == 8:
                    self.frame_index = 91
                    self.check = True
                #loaded_uppercut#
                if self.action == 9:
                    self.frame_index = 155
                    self.check = True
                #crouch_kick#
                if self.action == 10:
                    self.frame_index = 120
                    self.check = True
                #air_punch#
                if self.action == 11:
                    self.frame_index = 125
                    self.check = True
                #air_punch#
                if self.action == 12:
                    self.frame_index = 133
                    self.check = True
                #proj#
                if self.action == 13:
                    self.frame_index = 140
                    self.check = True
                    

            if self.player == 2:
                #forward#
                if self.action == 1:
                    self.frame_index = 11
                    self.check = True
                #backwards#
                if self.action == 2:
                    self.frame_index = 23
                    self.check = True
                #crouch#
                if self.action == 3:
                    self.frame_index = 33
                    self.check = True
                #jump#
                if self.action == 4:
                    self.frame_index = 40
                    self.check = True
                #punch#
                if self.action == 5:
                    self.frame_index = 52
                    self.check = True
                #crouch_punch#
                if self.action == 6:
                    self.frame_index = 91
                    self.check = True
                #kick#
                if self.action == 7:
                    self.frame_index = 57
                    self.check = True
                #loaded_kick
                if self.action == 8:
                    self.frame_index = 66
                    self.check = True
                #loaded_spin#
                if self.action == 9:
                    self.frame_index = 150
                    self.check = True
                #crouch_kick#
                if self.action == 10:
                    self.frame_index = 100
                    self.check = True
                #air_punch#
                if self.action == 11:
                    self.frame_index = 108
                    self.check = True
                #air_kick#
                if self.action == 12:
                    self.frame_index = 115
                    self.check = True
                #winning_animation#
                if self.action == 13:
                    self.action = 13
                    #self.frame_index = 140
                    self.check = True


        

    def update(self):

        self.action = 0
        self.frame_start()
            
        animation_cooldown = 60
        #Updates Image#
        self.image = self.animation_list[0][self.frame_index]
        #Check if enough time has passed#
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.frame_index = self.frame_index + 1
            self.update_time = pygame.time.get_ticks()
            
        #Check if animation has finished#

        if self.player == 1:

            #Stationary#
            if self.action == 0: 
                if self.frame_index >= self.length[self.action]:
                    self.frame_index = 0
                    self.check = False

            if self.jump == False:

                #Walk Forwards#
                if self.action == 1:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 10:
                        self.frame_index = 11
                        self.check = False

                #Walk Backwards#        
                if self.action == 2:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 22:
                        self.frame_index = 22
                        self.check = False

                #Punch_1#
                if self.action == 5:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 52:
                        self.frame_index = 52
                        self.check = False

                #crouch_punch#
                if self.action == 6:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 108:
                        self.frame_index = 109
                        self.check = False

                #kick#
                if self.action == 7:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 72:
                        self.frame_index = 73
                        self.check = False

                 #loaded_kick#
                if self.action == 8:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 90:
                        self.frame_index = 91
                        self.check = False

                #loaded_uppercut#
                if self.action == 9:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 154:
                        self.frame_index = 155
                        self.check = False

                 #crouch_kick#
                if self.action == 10:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 119:
                        self.frame_index = 120
                        self.check = False

                 #airborn_punch#
                if self.action == 11:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 124:
                        self.frame_index = 125
                        self.check = False

                #airborn_kick#
                if self.action == 12:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 132:
                        self.frame_index = 133
                        self.check = False

                #KAMEHAMEHA#
                if self.action == 13:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 139:
                        self.frame_index = 140
                        self.check = False

            if self.running_for == False and self.running_back == False:

                #Crouch#
                if self.action == 3:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 33:
                        self.frame_index = 38

                #Jump#
                if self.action == 4:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 35:
                        self.frame_index = 40
                        self.check = False

        if self.player == 2:

            #Stationary#
            if self.action == 0: 
                if self.frame_index >= self.length[self.action]:
                    self.frame_index = 0
                    self.check = False

            if self.jump == False:

                #Walk Forwards#
                if self.action == 1:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 10:
                        self.frame_index = 11
                        self.check = False

                #Walk Backwards#        
                if self.action == 2:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 22:
                        self.frame_index = 22
                        self.check = False

                #Punch_1#
                if self.action == 5:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 52:
                        self.frame_index = 52
                        self.check = False


                #crouch_punch#
                if self.action == 6:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 90:
                        self.frame_index = 91
                        self.check = False

                #kick#
                if self.action == 7:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 56:
                        self.frame_index = 57
                        self.check = False

                 #loaded_kick#
                if self.action == 8:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 65:
                        self.frame_index = 66
                        self.check = False

                #loaded_spin#
                if self.action == 9:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 149:
                        self.frame_index = 150
                        self.check = False

                 #crouch_kick#
                if self.action == 10:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 99:
                        self.frame_index = 100
                        self.check = False

                 #airborn_punch#
                if self.action == 11:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 107:
                        self.frame_index = 108
                        self.check = False

                #winning_animation#
                if self.action == 13:
                    if self.frame_index < 159:
                        self.frame_index = 160
                        self.check = False
                    if self.frame_index >= self.length[self.action]:
                        self.frame_index = 166
                        self.check = False

                

            if self.running_for == False and self.running_back == False:

                #Crouch#
                if self.action == 3:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 33:
                        self.frame_index = 38

                #Jump#
                if self.action == 4:
                    if self.frame_index >= self.length[self.action] or self.frame_index < 35:
                        self.frame_index = 40
                        self.check = False


    def difficulty(self, screen, enemy):

        if self.health_up == True:
            if self.health <= 350:
                if self.current_time > self.heal_time + 1000:
                    self.health += 5
                    print("Player 1 health:,", self.health)
                    self.heal_time = pygame.time.get_ticks()

        if self.health_down == True:
            if self.health <= 350:
                if self.current_time > self.heal_time + 1000:
                    self.health -= 5
                    print("Player 1 health:,", self.health)
                    self.heal_time = pygame.time.get_ticks()

        if enemy.health_up == True:
            if enemy.health <= 350:
                if enemy.current_time > enemy.heal_time + 1000:
                    enemy.health += 5
                    print("Player 2 health:,", enemy.health)
                    enemy.heal_time = pygame.time.get_ticks()

        if enemy.health_down == True:
            if enemy.health <= 350:
                if enemy.current_time > enemy.heal_time + 1000:
                    enemy.health -= 5
                    print("Player 2 health:,", self.health)
                    enemy.heal_time = pygame.time.get_ticks()
            

    def draw_health(self, screen, enemy):

        #Right
        
        pygame.draw.rect(screen, self.colour, pygame.Rect((600, 10, 350, 25)))
        pygame.draw.rect(screen, self.colour_yellow, pygame.Rect((600, 10, enemy.health, 25)))

        #Left
        
        pygame.draw.rect(screen, self.colour, pygame.Rect((100, 10, 350, 25)))
        pygame.draw.rect(screen, self.colour_yellow, pygame.Rect((100, 10, self.health, 25)))

    def draw_dash(self, screen, enemy):

        #Attributes#
        y_axis = 40

        one = 100
        two = 100
        three = 100

        #Right
        
        pygame.draw.rect(screen, self.colour_black, pygame.Rect((600, y_axis, 300, 10)))
        if enemy.dash_count_p2 > 0:
            pygame.draw.rect(screen, self.colour, pygame.Rect((600, y_axis, one, 10)))
        if enemy.dash_count_p2 > 1:
            pygame.draw.rect(screen, self.colour, pygame.Rect((700, y_axis, two, 10)))
        if enemy.dash_count_p2 > 2:
            pygame.draw.rect(screen, self.colour, pygame.Rect((800, y_axis, three, 10)))

        pygame.draw.rect(screen, self.colour_black, pygame.Rect((700, y_axis, 5, 10)))
        pygame.draw.rect(screen, self.colour_black, pygame.Rect((800, y_axis, 5, 10)))

        #Left
        
        pygame.draw.rect(screen, self.colour_black, pygame.Rect((100, y_axis, 300, 10)))
        if self.dash_count > 0:
            pygame.draw.rect(screen, self.colour_blue, pygame.Rect((100, y_axis, one, 10)))
        if self.dash_count > 1:
            pygame.draw.rect(screen, self.colour_blue, pygame.Rect((200, y_axis, two, 10)))
        if self.dash_count > 2:
            pygame.draw.rect(screen, self.colour_blue, pygame.Rect((300, y_axis, three, 10)))

        pygame.draw.rect(screen, self.colour_black, pygame.Rect((200, y_axis, 5, 10)))
        pygame.draw.rect(screen, self.colour_black, pygame.Rect((300, y_axis, 5, 10)))
    

    def crouch(self, surface):

        #Key Binds#
        
        keys = pygame.key.get_pressed()

        if self.player == 1:


            if keys[pygame.K_s] and self.grounded == True and self.running_for == False and self.running_back == False and self.stunned == False:
                if self.standing_lock == False:
                    self.crouched = True
                    self.timer = False
                    self.dash_check = False
                    self.timer_right = False
                    self.dash_check_right = False
                    self.rect.y = 440
                    self.height = 180
                    self.rect = pygame.Rect((self.rect.x, self.rect.y - 50, 120, self.height))
    
            if keys[pygame.K_s] == False and self.grounded == True and self.stunned == False:
                if self.crouched_lock == False:
                    self.rect.y = 360
                    self.height = 220
                    self.crouched = False
                    self.rect = pygame.Rect((self.rect.x, self.rect.y - 40, 120, self.height))

        if self.player == 2:

            if keys[pygame.K_k] and self.grounded == True and self.running_for == False and self.running_back == False and self.stunned == False:
                if self.standing_lock == False:
                    self.crouched = True
                    self.timer = False
                    self.dash_check = False
                    self.timer_right = False
                    self.dash_check_right = False
                    self.rect.y = 440
                    self.height = 180
                    self.rect = pygame.Rect((self.rect.x, self.rect.y - 50, 120, self.height))
                
            if keys[pygame.K_k] == False and self.grounded == True and self.stunned == False:
                if self.crouched_lock == False:
                    self.rect.y = 360
                    self.height = 220
                    self.crouched = False
                    self.rect = pygame.Rect((self.rect.x, self.rect.y - 40, 120, self.height))

    def dash(self, screen, screen_height, screen_width, enemy, x_dir, num):

            if num == 1:
                x_dir = -20
            if num == 2:
                x_dir = 20

            if self.player == 1:
                if self.dash_count > 0:
                    self.x_vel += x_dir
                    self.init_pos = self.rect.x
                    self.cap = True
                    
            if self.player == 2:
                if self.dash_count > 0:
                    self.x_vel += x_dir
                    self.init_pos = self.rect.x
                    self.cap_2 = True
            
    def movement(self, screen, screen_height, screen_width, enemy):

        #Variables#

        speed = 5
        xmov = 0
        ymov = 0
        gravity = 1.5
        time_check = 0
        x_dir = 10
        self.crouched_lock = False
        self.standing_lock = False
        collision_tolerance = 10
        self.running_for = False
        self.running_back = False
        self.crouch_punch = False
        self.crouch_kick = False
        self.air_punch = False
        self.air_kick = False
        self.new = False
        self.standing = False

        #Special moves which require meter#
        self.loaded_kick = False
        self.loaded_uppercut = False

        #self.current_time continuesly checks the current frame#

        self.current_time = pygame.time.get_ticks()

        #Limits dash distance#

        if self.player == 1:
            if self.cap == True and self.dash_count > 0:
                if self.rect.x > self.init_pos + 250 or self.rect.x < self.init_pos - 250:
                    self.x_vel = 0
                    self.dash_count -= 1
                    self.dash_time = pygame.time.get_ticks()
                    self.cap = False
                    
        if self.player == 2:
            if self.cap_2 == True and self.dash_count_p2 > 0:
                if self.rect.x > self.init_pos + 250 or self.rect.x < self.init_pos - 250:
                    self.x_vel = 0
                    self.dash_count_p2 -= 1
                    self.dash_time = pygame.time.get_ticks()
                    self.cap_2 = False

        if self.player == 1:
            if self.dash_count <= 2:
                if self.current_time > self.dash_time + 2000:
                    self.dash_count += 1
                    self.dash_time = pygame.time.get_ticks()
        
        if self.player == 2:
            if self.dash_count_p2 <= 2:
                if self.current_time > self.dash_time + 2000:
                    self.dash_count_p2 += 1
                    self.dash_time = pygame.time.get_ticks()

        if self.dash_count < 0:
            self.dash_count = 0

        if self.dash_count_p2 < 0:
            self.dash_count_p2 = 0
            
        #Conditions for enemy getting hit#

        if enemy.stunned == True:
            if self.current_time > self.hit_timer + 400:
                enemy.stunned = False
                self.hit_counter = 0


        if self.player == 1:

            if self.current_time > self.button_time + 1000:
                self.loaded_kick = False

            if self.current_time > self.button_time + 500:
                self.punch_1 = False

            if self.current_time > self.button_time + 500:
                self.kick = False

        #Key Binds#
        
        keys = pygame.key.get_pressed()

        #Movement#

        #Jumping# #Took this from Coding With Russ#

        if self.player == 1 and self.stunned == False:
            if keys[pygame.K_w] and self.grounded == True:

                self.y_vel = -30
                self.grounded = False
                self.jump = True

        if self.player == 2 and self.stunned == False:
            if keys[pygame.K_i] and self.grounded == True:

                self.y_vel = -30
                self.grounded = False
                self.jump = True


        self.y_vel += gravity
        ymov += self.y_vel

        ## End of Coding With Russ ##

        if self.rect.bottom + ymov > screen_height - self.floor_collision:
            
                self.y_vel = 0
                ymov = screen_height - 60 - self.rect.bottom
                self.grounded = True
                self.jump = False
                    
        #Flips characters if they change position#
        
        if enemy.rect.centerx < self.rect.centerx:
            self.flip = False
        else:
            self.flip = True

        #self.attacking prevents movement whilst using an attack#
            
        if self.attacking == True or self.p2_attacking == True:
            move = False

        #Parameters to stop player leaving map#

        if self.rect.x < -100:
            self.rect.x = screen_width - 100
           
        if self.rect.x > screen_width:
            self.rect.x = -50

        #Player 1 Movement#

        if self.move == True and self.player == 1:
            if keys[pygame.K_a] and keys[pygame.K_d] == False and self.crouched == False:

                if self.stunned == False:
                    xmov = xmov - speed
                    self.button_time = pygame.time.get_ticks()
                    if self.jump == False:
                        if self.flip == True:
                            self.running_back = True
                        else:
                            self.running_for = True

                self.dash_check = True
                #print("dash_check is good")
                self.button_time = pygame.time.get_ticks()

            if keys[pygame.K_a] == False and keys[pygame.K_d] == False and self.crouched == False and self.grounded == True and self.dash_check == True:
                self.timer = True                

                if self.current_time > self.button_time + 40:
                    self.timer = False
                    self.dash_check = False

            if keys[pygame.K_a] and keys[pygame.K_d] == False and self.crouched == False and self.timer == True:
                self.button_time = pygame.time.get_ticks()
                number = 1
                fighter_1.dash(screen, screen_height, screen_width, fighter_2, x_dir, number)
                self.dash_check = False
                self.timer = False
                   
            if keys[pygame.K_d] and keys[pygame.K_a] == False and self.crouched == False:

                if self.stunned == False:
                    xmov = xmov + speed
                    if self.jump == False:
                        if self.flip == True:
                            self.running_for = True
                        else:
                            self.running_back = True

                self.dash_check_right = True
                self.button_time = pygame.time.get_ticks()

            if keys[pygame.K_d] == False and keys[pygame.K_a] == False and self.crouched == False and self.grounded == True and self.dash_check_right == True:
                self.timer_right = True                

                if self.current_time > self.button_time + 50:
                    self.timer_right = False
                    self.dash_check_right = False

            if keys[pygame.K_d] and keys[pygame.K_a] == False and self.crouched == False and self.timer_right == True:
                self.button_time = pygame.time.get_ticks()
                number = 2
                fighter_1.dash(screen, screen_height, screen_width, fighter_2, x_dir, number)
                self.dash_check_right = False
                self.timer_right = False

            if keys[pygame.K_a] and keys[pygame.K_d] and self.crouched == False:
                self.running_back = False
                self.running_for = False
                self.stationary = True

        #Player 2 Movement#

        if self.move == True and self.player == 2:
             
            if keys[pygame.K_j] and self.crouched == False:

                if self.stunned == False:
                    xmov = xmov - speed
                    if self.jump == False:
                        if self.flip == False:
                            self.running_for = True
                        else:
                            self.running_back = True

                self.dash_check = True
                self.button_time = pygame.time.get_ticks()
                
            if keys[pygame.K_j] == False and keys[pygame.K_l] == False and self.crouched == False and self.grounded == True and self.dash_check == True:
                self.timer = True                

                if self.current_time > self.button_time + 50:
                    self.timer = False
                    self.dash_check = False

            if keys[pygame.K_j] and keys[pygame.K_l] == False and self.crouched == False and self.timer == True and self.dash_count_p2 > 0:
                self.button_time = pygame.time.get_ticks()
                number = 1
                fighter_2.dash(screen, screen_height, screen_width, fighter_2, x_dir, number)
                self.dash_check = False
                self.timer = False
                   
            if keys[pygame.K_l] and self.crouched == False:

                if self.stunned == False:
                    xmov = xmov + speed
                    if self.jump == False:
                        if self.flip == False:
                            self.running_back = True
                        else:
                            self.running_for = True

                self.dash_check_right = True
                self.button_time = pygame.time.get_ticks()

            if keys[pygame.K_l] == False and keys[pygame.K_j] == False and self.crouched == False and self.grounded == True and self.dash_check_right == True:
                self.timer_right = True                

                if self.current_time > self.button_time + 50:
                    self.timer_right = False
                    self.dash_check_right = False

            if keys[pygame.K_l] and keys[pygame.K_j] == False and self.crouched == False and self.timer_right == True and self.dash_count_p2 > 0:
                self.button_time = pygame.time.get_ticks()
                number = 2
                fighter_2.dash(screen, screen_height, screen_width, fighter_2, x_dir, number)
                self.dash_check_right = False
                self.timer_right = False

            if keys[pygame.K_l] and keys[pygame.K_j]  and self.crouched == False:
                self.running_back = False
                self.running_for = False
                self.stationary = True
            
            #Checks which attack has been used#
        if self.player == 1 and self.attacking == False and self.stunned == False:
            if keys[pygame.K_e] or keys[pygame.K_r] or keys[pygame.K_4]:

                self.button_time = pygame.time.get_ticks()
                self.move = False

                
                if keys[pygame.K_e]:
                    self.attack_type = 1 #punch#
                if keys[pygame.K_r]:
                    self.attack_type = 2 #kick#
                if keys[pygame.K_4] and self.grounded == True and self.crouched == False:
                    self.attack_type = 4 #loaded_kick
                if keys[pygame.K_4] and keys[pygame.K_e]:
                    self.attack_type = 5

        if keys[pygame.K_e] == False and keys[pygame.K_r] == False and keys[pygame.K_4] == False:
            self.attacking = False


        if self.player == 2 and self.p2_attacking == False and self.stunned == False and self.attack_type != 5:
            if keys[pygame.K_o] or keys[pygame.K_p] or keys[pygame.K_0]:

                self.button_time = pygame.time.get_ticks()
                self.move = False
                
                if keys[pygame.K_o]:
                    self.attack_type = 1 #punch#
                if keys[pygame.K_p]:
                    self.attack_type = 2 #kick#
                if keys[pygame.K_0]:
                    self.attack_type = 4 #loaded_kick
                if keys[pygame.K_0] and keys[pygame.K_o]:
                    self.attack_type = 5

        if keys[pygame.K_o] == False and keys[pygame.K_p] == False and keys[pygame.K_0] == False:
            self.p2_attacking = False

        if self.player == 1:

            #print(self.attack_type)

            if self.grounded == True and self.move == True and self.crouched == False:
                self.attack_type = 0

            if self.attack_type == 1 and self.grounded == True:
                if self.current_time > self.button_time + 200:
                    self.punch_1 = False
                    self.hitbox = True
                    self.move = True
                    self.attack_type = 0

            if self.attack_type == 1 and self.grounded == False:
                self.move = True
                if self.current_time > self.button_time + 500:
                    self.air_punch = False
                    self.hitbox = True
                    self.attack_type = 0

            if self.attack_type == 1 and self.crouched == True:
                if self.current_time > self.button_time + 500:
                    self.crouch_punch = False
                    self.hitbox = True
                    self.crouched_lock = False
                    self.attack_type = 0
                    
            if self.attack_type == 2:
                if self.current_time > self.button_time + 300:
                    self.kick = False
                    self.hitbox = True
                    self.move = True
                    self.attack_type = 0

            if self.attack_type == 2 and self.grounded == False:
                self.move = True
                if self.current_time > self.button_time + 500:
                    self.air_kick = False
                    self.hitbox = True
                    self.attack_type = 0

            if self.attack_type == 2 and self.crouched == True:
                self.move = True
                if self.current_time > self.button_time + 500:
                    self.crouch_kick = False
                    self.hitbox = True
                    self.attack_type = 0


            if self.attack_type == 4:
                if self.current_time > self.button_time + 800:
                    self.loaded_kick = False
                    self.hitbox = True
                    self.move = True
                    self.attack_type = 0
                    self.hitbox = True

            if self.attack_type == 5:
                if self.current_time > self.button_time + 600:
                    self.loaded_kick = False
                    self.hitbox = True
                    self.move = True
                    self.hitbox = True
                    self.attack_type = 0
                    self.dash_count = self.dash_count - 3
                    
        if self.player == 2:

            if self.grounded == True and self.move == True and self.crouched == False:
                self.attack_type = 0

            if self.attack_type == 1 and self.grounded == True:
                if self.current_time > self.button_time + 200:
                    self.punch_1 = False
                    self.hitbox = True
                    self.move = True
                    self.attack_type = 0

            if self.attack_type == 1 and self.grounded == False:
                self.move = True
                if self.current_time > self.button_time + 500:
                    self.air_punch = False
                    self.hitbox = True
                    self.attack_type = 0 

            if self.attack_type == 2:
                if self.current_time > self.button_time + 610:
                    self.kick = False
                    self.hitbox = True
                    self.move = True
                    self.attack_type = 0

            if self.attack_type == 2 and self.grounded == False:
                self.move = True
                if self.current_time > self.button_time + 500:
                    self.air_kick = False
                    self.hitbox = True
                    self.attack_type = 0

            if self.attack_type == 2 and self.crouched == True:
                self.move = True
                if self.current_time > self.button_time + 500:
                    self.crouch_kick = False
                    self.hitbox = True
                    self.attack_type = 0

            if self.attack_type == 4:
                if self.current_time > self.button_time + 800:
                    self.loaded_kick = False
                    self.hitbox = True
                    self.move = True
                    self.attack_type = 0
                    self.hitbox = True

            if self.attack_type == 5:
                if self.current_time > self.button_time + 400:
                    self.loaded_kick = False
                    self.x_vel = 0
                    self.hitbox = True
                    self.move = True
                    self.hitbox = True
                    self.dash_count_p2 = self.dash_count_p2 - 3
                    self.attack_type = 0
                    
        #Updates the Movement#

        xmov += self.x_vel
        
        self.rect.x += xmov
        self.rect.y += ymov

        #Checks to see if the player is attacking#

        self.fist = True
        self.leg = True

        fighter_1.attack(screen, screen_height, screen_width, fighter_2)
        fighter_2.attack(screen, screen_height, screen_width, fighter_1)

    def attack(self, screen, screen_height, screen_width, enemy):

        #Variables#

        keys = pygame.key.get_pressed()

        #sprite animation variables#

        #Variables for size#
        
        arm_length = 150
        arm_thick = 30

        leg_length = 225
        leg_thick = 40
        leg_air_thick = 80

        #flip Positions#
        pp = 50
        kp = 0
        x_dir = 10

        if self.flip == True:
            kbd = 200
        else:
            kbd = -200

        if self.flip == False:
            pp = -100
            kp = -150
            x_dir = -10

        play1_attack = pygame.Rect(self.rect.x, self.rect.y + 40, 0, 0)

        #Punch conditions#
        
        if self.attack_type == 1 and self.crouched == False and self.grounded == True:
            self.attacking = True
            self.p2_attacking = True
            self.standing_lock = True
            self.damage = 10

            if self.jump == False:
                self.punch_1 = True

            #Animation hitbox and timing changes#

            if self.hitbox == True:
                play1_attack = pygame.Rect(self.rect.x + pp, self.rect.y + 10, arm_length, arm_thick)
                self.hitbox_time = pygame.time.get_ticks()
                self.standing = True
                self.attacking = True
                self.hitbox = False
                  
        #Crouch punch conditions#
        
        if self.attack_type == 1 and self.crouched == True:
            self.attacking = True
            self.p2_attacking = True
            self.crouched_lock = True
            self.damage = 10

            #Animation hitbox and timing changes#

            if self.hitbox == True:
                play1_attack = pygame.Rect(self.rect.x + pp, self.rect.y + 75, arm_length, arm_thick)
                self.hitbox_time = pygame.time.get_ticks()
                self.hitbox = False

                
            if self.jump == False:
                self.crouch_punch = True

        #Air punch conditions#
        
        if self.attack_type == 1 and self.grounded == False:
            self.damage = 10

            #Animation hitbox and timing changes#

            if self.hitbox == True:

                if self.current_time > self.button_time + 150:
                    play1_attack = pygame.Rect(self.rect.x + pp, self.rect.y + 50, arm_length, arm_thick)
                    self.hitbox = False

                self.hitbox_time = pygame.time.get_ticks()

            self.air_punch = True
            if self.air_punch == True:
                self.jump = False
            
        #kick conditions#
        
        if self.attack_type == 2 and self.crouched == False and self.grounded == True:
            self.attacking = True
            self.p2_attacking = True
            self.damage = 15
            self.standing_lock = True
            
            #Animation hitbox and timing changes#

            if self.player == 1:
                if self.hitbox == True:
                    if self.current_time > self.button_time + 150:
                        play1_attack = pygame.Rect(self.rect.x + kp, self.rect.y + 50, leg_length, leg_thick)
                        self.hitbox = False
                        self.hitbox_time = pygame.time.get_ticks()

            if self.player == 2:
                if self.hitbox == True:
                    if self.current_time > self.button_time + 150:
                        self.damage = 25
                        play1_attack = pygame.Rect(self.rect.x + kp, self.rect.y - 5, leg_length, leg_thick)
                        self.hitbox = False
                        self.hitbox_time = pygame.time.get_ticks()
 
            if self.jump == False:
                self.kick = True

        #crouch_kick conditions#
        
        if self.attack_type == 2 and self.crouched == True:
            self.attacking = True
            self.p2_attacking = True
            self.crouched_lock = True

            if self.flip == False:
                pp = -95
            #Animation hitbox and timing changes#

            if self.hitbox == True:
                
                if self.player == 1:
                    if self.current_time > self.button_time + 110:
                        self.damage = 15
                        play1_attack = pygame.Rect(self.rect.x + kp, self.rect.y + 110, leg_length, leg_thick)
                        self.hitbox = False
                        self.hitbox_time = pygame.time.get_ticks()

                if self.player == 2:
                    if self.current_time > self.button_time + 130:
                        self.damage = 25
                        play1_attack = pygame.Rect(self.rect.x + kp, self.rect.y + 140, leg_length, leg_thick)
                        self.hitbox = False
                        self.hitbox_time = pygame.time.get_ticks()
                        
                
            if self.jump == False:
                self.crouch_kick = True

        #Air kick conditions#
        
        if self.attack_type == 2 and self.grounded == False:
            self.damage = 15

            if self.flip == False:
                pp = -95
            #Animation hitbox and timing changes#

            if self.hitbox == True:
                if self.current_time > self.button_time + 90:
                    play1_attack = pygame.Rect(self.rect.x + kp, self.rect.y + 50, leg_length, leg_thick)
                    self.hitbox_time = pygame.time.get_ticks()
                    self.hitbox = False

                
            self.air_kick = True
            if self.air_kick == True:
                self.jump = False

        #loaded_kick conditions#
        if self.attack_type == 4 and self.crouched == False and self.jump == False:
            self.attacking = True
            self.p2_attacking = True
            self.standing_lock = True
            self.grounded = False
            self.damage = 80

            if self.flip == False:
                pp = -95
            #Animation hitbox and timing changes#

            if self.hitbox == True:
                if self.current_time > self.button_time + 650:
                    play1_attack = pygame.Rect(self.rect.x + kp, self.rect.y + 50, leg_length, leg_thick)
                    self.hitbox = False
                    
                self.hitbox_time = pygame.time.get_ticks()
  
            if self.jump == False:
                self.loaded_kick = True
                
        #loaded_uppercut conditions#
        if self.attack_type == 5 and self.crouched == False and self.player == 1 and self.dash_count == 3:
            self.attacking = True
            self.damage = 25
            self.standing_lock = True
            play1_attack = pygame.Rect(self.rect.x + pp, self.rect.y - 50, 100, 200)

            if self.flip == False:
                pp = -95
            #Animation hitbox and timing changes#

            if self.hitbox == True:
                if self.current_time < self.button_time + 250:
                    #play1_attack = pygame.Rect(self.rect.x + pp, self.rect.y - 50, 100, 200)
                    self.hitbox_time = pygame.time.get_ticks()
                    self.hitbox = False

                    self.y_vel = -30
                    self.grounded = False
                    #self.jump = True

            if self.jump == False:
                self.loaded_uppercut = True

        #BIG_SCHPIN conditions#
        if self.attack_type == 5 and self.crouched == False and self.player == 2 and self.dash_count_p2 == 3:
            self.damage = 10
            play1_attack = pygame.Rect(self.rect.x + pp, self.rect.y, 50, 50)

            if self.flip == False:
                pp = -95
            #Animation hitbox and timing changes#

            if self.hitbox == True:
                self.hitbox_time = pygame.time.get_ticks()
                self.hitbox = False
                self.x_vel = -30
                self.grounded = False

            if self.jump == False:
                self.loaded_uppercut = True

        #Checks to see if attack landed with enemy#
        
        if play1_attack.colliderect(enemy.rect):
            self.hit_counter += 1
            self.hit_timer = pygame.time.get_ticks()
            enemy.health -= self.damage
            enemy.stunned = True

            if self.flip == True:
                enemy.rect.x += 20
            else:
                enemy.rect.x -= 20

            if self.hit_counter == 6:
                self.hitbox = False
                enemy.rect.x += kbd
                self.hit_counter = 0
                if enemy.rect.x > screen_width - 20:
                    enemy.rect.x = 0
                if enemy.rect.x < 0 + 20:
                    enemy.rect.x = screen_width - 20

    def EndGame(self, screen, enemy, Back_Out):

        if enemy.health <= 0:
            print("player 1 win")
            
            self.rect.x = 200
            self.rect.y = 360
            self.health = 350
            self.dash_count = 3
            
            enemy.rect.x = 700
            enemy.rect.y = 360
            enemy.health = 350
            self.dash_count_p2 = 3
            
            EndScreen(screen)

        if self.health <= 0:
            print("player 2 win")
            
            self.rect.x = 200
            self.rect.y = 360
            self.health = 350
            self.dash_count = 3
            
            enemy.rect.x = 700
            enemy.rect.y = 360
            enemy.health = 350
            self.dash_count_p2 = 3
            
            EndScreen(screen)

        if Back_Out == True:
            print("you win")
            
            self.rect.x = 200
            self.rect.y = 360
            self.health = 350
            self.dash_count = 3
            
            enemy.rect.x = 700
            enemy.rect.y = 360
            enemy.health = 350
            self.dash_count_p2 = 3
            
            EndScreen(screen)

def Pause(screen, Back_Out):

    pause = True

    while pause:

        pygame.display.update()

        if resume_button.draw() == True:
            return

        if exit_symbol_button.draw() == True:
            Back_Out = True
            fighter_1.EndGame(screen, fighter_2, Back_Out)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        clock.tick(15)

def Power_Scale(screen, P1_DIFF , P2_DIFF): 

    back_start = False

    run = True
    while run == True:

        clock.tick(60)

        #Event Handler#
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        screen.fill(Black)

        if start_button.draw() == True:
            #Game Subroutine#
            Game(fighter_1, fighter_2, clock)

        #Stat changers for player 1#

        if easy_button.draw() == True:
            print("easy")
            P1_DIFF[0] = True

        if normal_button.draw() == True:
            print("normal")
            P1_DIFF[1] = True

        if hard_button.draw() == True:
            print("hard")
            P1_DIFF[2] = True
            
        #Stat changers for player 2#

        if easy_button_2.draw() == True:
            print("easy")
            P2_DIFF[0] = True

        if normal_button_2.draw() == True:
            print("normal")
            P2_DIFF[1] = True

        if hard_button_2.draw() == True:
            print("hard")
            P2_DIFF[2] = True

        #return to menu#

        if back_button.draw() == True:
            back_start = True
            print("Start")
            if back_start == True:
                return
                back_start = False

        #updates display#

        pygame.display.update()

def EndScreen(screen):

    back_start = False

    run = True
    while run == True:

        clock.tick(60)

        #Event Handler#
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        screen.fill(Black)

        if quit_button.draw() == True:
             pygame.quit()

        if back_button.draw() == True:
            back_start = True
            print("Start")
            if back_start == True:
                Menu(screen)
                back_start = False
    
        #updates display#

        pygame.display.update()

def Game(fighter_1, fighter_2, clock):

    pause_start = False

    fighter_1.Check_Stat(fighter_2, P1_DIFF, P2_DIFF)

    run = True
    while run == True:

        #Event Handler#
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        #Draw background#
        
        draw_bg(bg_image)

        #Pause Button#

        if pause_symbol_button.draw() == True:
            pause_start = True
            print("Pause")
            if pause_start == True:
                Pause(screen, Back_Out)
                pause_start = False

        clock.tick(60)

        # Player 1 Mobility #
        
        fighter_1.crouch(screen)
        fighter_1.movement(screen, SCREEN_HEIGHT, SCREEN_WIDTH, fighter_2)

        #fighter_2.crouch(screen)

        fighter_2.crouch(screen)
        fighter_2.movement(screen, SCREEN_HEIGHT, SCREEN_WIDTH, fighter_1)
        

        #Update fighters#

        fighter_1.update()
        fighter_2.update()
        

        #Draw fighters#
        
        fighter_1.draw(screen)
        fighter_2.draw(screen)

        #Difficulty changes#

        fighter_1.difficulty(screen, fighter_2)

        #Draw Health#

        fighter_1.draw_health(screen, fighter_2)

        #Draw Dash#

        fighter_1.draw_dash(screen, fighter_2)

        #updates display#

        pygame.display.update()

        #Checks to see if the game has ended#

        fighter_1.EndGame(screen, fighter_2, Back_Out)


def Menu(screen):

    menu = True
    while menu == True:

        #FPS#

        clock.tick(60)

        screen.fill((250, 250, 250))

        screen.blit(Road_Brawler, (100, 0))

        if start_button.draw() == True:
            game_start = True
            print("Start")
            if game_start == True:

                Power_Scale(screen, P1_DIFF, P2_DIFF)

        if quit_button.draw() == True:
             pygame.quit()
             quit()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        #updates display#

        pygame.display.update()
    



#Create Button#

start_button = Button(SCREEN_WIDTH // 2.5, 275, start_image, start_image_down, 3.5)
options_button = Button(SCREEN_WIDTH // 2.5, 275, setting_image, setting_image_down, 3.5)
quit_button = Button(SCREEN_WIDTH // 2.5, 350, quit_image, quit_image_down, 3.5)
pause_button = Button(0, 0, pause_image, pause_image_down, 3.5)
resume_button = Button(SCREEN_WIDTH // 2.5, 0, resume_image, resume_image_down, 3.5)
back_button = Button(SCREEN_WIDTH // 2.5, 450, back_image, back_image_down, 3.5)
pause_symbol_button = Button(0, 0, pause_symbol, pause_symbol, 3.5)
exit_symbol_button = Button(SCREEN_WIDTH // 2.1, -7, exit_symbol, exit_symbol, 3.5)


SWP = 18
#Player_1 stat buttons#
easy_button = Button(SCREEN_WIDTH // SWP, SCREEN_HEIGHT // 2.7, easy_symbol, easy_symbol_down, 3.5)
normal_button = Button(SCREEN_WIDTH // SWP, SCREEN_HEIGHT // 2, normal_symbol, normal_symbol_down, 3.5)
hard_button = Button(SCREEN_WIDTH // SWP, SCREEN_HEIGHT // 1.55, hard_symbol, hard_symbol_down, 3.5)

#Player_2 stat buttons#
easy_button_2 = Button(SCREEN_WIDTH // 1.35, SCREEN_HEIGHT // 2.7, easy_symbol, easy_symbol_down, 3.5)
normal_button_2 = Button(SCREEN_WIDTH // 1.35, SCREEN_HEIGHT // 2, normal_symbol, normal_symbol_down, 3.5)
hard_button_2 = Button(SCREEN_WIDTH // 1.35, SCREEN_HEIGHT // 1.55, hard_symbol, hard_symbol_down, 3.5)


#Create two fighters#

fighter_1 = Fighter(200, 360, 100, 180, True, P1_DATA, P1_LENGTH_DATA, player1_sheet, player1_steps, 1, Back_Out)
fighter_2 = Fighter(700, 360, 100, 180, False, P2_DATA, P2_LENGTH_DATA, player2_sheet, player2_steps, 2, Back_Out)

#Menu Check Criteria#

game_start = False
option_start = False

#Game Loop#

run = True
while run == True:

    Menu(screen)

    #Event Handler#
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    #updates display#

    pygame.display.update()

#exit pygame#
pygame.quit()
