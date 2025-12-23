# -*- coding: utf-8 -*-
import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("小开门")

WHITE = (255, 255, 255)

try:
    cat_init = pygame.image.load(r"C:\Users\Asus\Desktop\pictures&audio\init.jpg")
    cat_right = pygame.image.load(r"C:\Users\Asus\Desktop\pictures&audio\cat_right.png")
    cat_left = pygame.image.load(r"C:\Users\Asus\Desktop\pictures&audio\cat_left.png")
    paper = pygame.image.load(r"C:\Users\Asus\Desktop\pictures&audio\paper.png")
    carrot = pygame.image.load(r"C:\Users\Asus\Desktop\pictures&audio\carrot.png")
    
    cat_size = (200, 200)
    item_size = (150, 150)
    cat_init = pygame.transform.scale(cat_init, cat_size)
    cat_right = pygame.transform.scale(cat_right, cat_size)
    cat_left = pygame.transform.scale(cat_left, cat_size)
    paper = pygame.transform.scale(paper, item_size)
    carrot = pygame.transform.scale(carrot, item_size)

    paper_sound = pygame.mixer.Sound(r"C:\Users\Asus\Desktop\pictures&audio\paper.mp3")
    carrot_sound = pygame.mixer.Sound(r"C:\Users\Asus\Desktop\pictures&audio\carrot.mp3")
    success_sound = pygame.mixer.Sound(r"C:\Users\Asus\Desktop\pictures&audio\zhengbang.mp3")
    
except FileNotFoundError as e:
    print(f"资源加载失败：{e}")
    print("请检查图片/语音文件路径是否正确，确保文件存在！")
    sys.exit()

current_cat = cat_init
target_choice = None
cat_choice = None
is_correct = None
wrong_count = 0
MAX_WRONG = 3

cat_pos = (300, 150)
paper_pos = (200, 400)
carrot_pos = (450, 400)

running = True
while running:
    screen.fill(WHITE)
    
    screen.blit(paper, paper_pos)
    screen.blit(carrot, carrot_pos)
    screen.blit(current_cat, cat_pos)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.KEYDOWN:            
            if event.key == pygame.K_a:
                paper_sound.play()
                pygame.time.delay(750)
                target_choice = "纸巾"
                random_choice = random.randint(0, 1)
                
                if wrong_count >= MAX_WRONG - 1:
                    cat_choice = "纸巾"
                    pygame.time.delay(1000)
                    current_cat = cat_right
                    is_correct = True
                    wrong_count = 0
                    success_sound.play()
                    print("蒸蚌！")
                else:
                    if random_choice == 0:
                        cat_choice = "纸巾"
                        pygame.time.delay(1000)
                        current_cat = cat_right
                        is_correct = True
                        wrong_count = 0
                        success_sound.play()
                        print("蒸蚌！")
                    else:
                        cat_choice = "萝卜"
                        pygame.time.delay(750)
                        current_cat = cat_left
                        is_correct = False
                        wrong_count += 1
            
            elif event.key == pygame.K_s:
                carrot_sound.play()
                pygame.time.delay(750)
                target_choice = "萝卜"
                random_choice = random.randint(0, 1)
                
                if wrong_count >= MAX_WRONG - 1:
                    cat_choice = "萝卜"
                    pygame.time.delay(1400)
                    current_cat = cat_left
                    is_correct = True
                    wrong_count = 0
                    success_sound.play()
                    print("蒸蚌！")
                else:
                    if random_choice == 1:
                        cat_choice = "萝卜"
                        pygame.time.delay(1400)
                        current_cat = cat_left
                        is_correct = True
                        wrong_count = 0
                        success_sound.play()
                        print("蒸蚌！")
                    else:
                        cat_choice = "纸巾"
                        pygame.time.delay(750)
                        current_cat = cat_right
                        is_correct = False
                        wrong_count += 1
    
    pygame.display.flip()

pygame.quit()
sys.exit()