"""
Runner Game - Endless Runner Style
Character auto-runs right with parallax scrolling background
"""

import pygame
import sys
from player import Player
from ui import UI
from obstacle import ObstacleManager
from coin import CoinManager
from jewel import JewelManager
from enemy import EnemyManager
from level import Level

pygame.init()

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 600
FPS = 60
GAME_TITLE = "Runner Game"
BG_COLOR = (135, 206, 235)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        
        self.state = "menu"
        self.player = Player(x=100, y=300)
        self.ui = UI()
        self.obstacle_manager = ObstacleManager(SCREEN_WIDTH, ground_y=500)
        self.coin_manager = CoinManager(SCREEN_WIDTH, ground_y=500)
        self.jewel_manager = JewelManager(SCREEN_WIDTH, ground_y=500)
        self.enemy_manager = EnemyManager(SCREEN_WIDTH, ground_y=500)
        self.level = Level()
        
        self.distance = 0
        self.score = 0
        self.coins_collected = 0
        self.jewel_points = 0
        self.jewel_count = 0
        self.camera_x = 0
        self.player_health = 100
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                
                if self.state == "menu" and event.key == pygame.K_SPACE:
                    self.state = "playing"
                    self.reset_game()
                
                elif self.state == "playing":
                    if event.key == pygame.K_SPACE or event.key == pygame.K_w:
                        self.player.jump()
                    if event.key == pygame.K_x:
                        self.player.attack()
                    if event.key == pygame.K_p:
                        self.state = "pause"
                
                elif self.state == "pause" and event.key == pygame.K_p:
                    self.state = "playing"
                
                elif self.state == "level_complete" and event.key == pygame.K_SPACE:
                    self.advance_to_next_level()
                
                elif self.state == "level_complete" and event.key == pygame.K_q:
                    self.state = "menu"
                
                elif self.state == "game_over" and event.key == pygame.K_SPACE:
                    self.state = "menu"
    
    def update(self):
        if self.state == "playing":
            self.player.update()
            
            # Camera follows player
            self.camera_x = self.player.x - 200
            
            # Update distance in current level
            self.distance = self.player.x
            self.level.update(self.distance)
            
            # Check if there are enemies on screen
            has_enemies_on_screen = len(self.enemy_manager.enemies) > 0
            
            # Update obstacles with difficulty scaling (stop spawning if enemies present)
            self.obstacle_manager.update(self.camera_x, self.distance, has_enemies_on_screen)
            
            # Update coins (stop spawning if enemies present)
            self.coin_manager.update(self.camera_x, self.distance, has_enemies_on_screen)
            
            # Update jewels (stop spawning if enemies present)
            self.jewel_manager.update(self.camera_x, self.distance, has_enemies_on_screen)
            
            # Update enemies (from level 2 onwards)
            self.enemy_manager.update(self.camera_x, self.distance, self.level.current_level)
            
            # Check collision with obstacles
            collisions = self.obstacle_manager.get_collisions(self.player)
            if collisions:
                self.state = "game_over"
            
            # Check collision with coins
            coin_collisions = self.coin_manager.get_collisions(self.player)
            if coin_collisions:
                self.coins_collected = self.coin_manager.coins_collected
            
            # Check collision with jewels
            jewel_collisions = self.jewel_manager.get_collisions(self.player)
            if jewel_collisions:
                self.jewel_points = self.jewel_manager.total_jewel_points
                # Count total jewels collected
                self.jewel_count = sum(self.jewel_manager.jewels_collected.values())
                # Count total jewels collected
                self.jewel_count = sum(self.jewel_manager.jewels_collected.values())
            
            # Check enemy collisions (level 2+)
            enemy_collisions = self.enemy_manager.get_collisions(self.player)
            if enemy_collisions:
                self.player_health -= 10
                for enemy in enemy_collisions:
                    enemy.x += 20  # Knockback
                if self.player_health <= 0:
                    self.state = "game_over"
            
            # Check if player attacks hit enemies
            if self.player.is_attacking:
                for enemy in self.enemy_manager.enemies:
                    if self.player.get_attack_rect().colliderect(enemy.get_rect()):
                        if enemy.take_damage(25):
                            self.score += 100
            
            # Calculate score: coins (10 points each) + jewels (variable points) + cumulative
            level_score = (self.coins_collected * 10) + self.jewel_points
            self.score = self.level.cumulative_score + level_score
            
            # Check if level is complete
            if self.level.check_level_complete():
                self.state = "level_complete"
            
            # Game over if player falls
            if self.player.y > SCREEN_HEIGHT:
                self.state = "game_over"
    
    def draw(self):
        self.screen.fill(BG_COLOR)
        
        if self.state == "menu":
            self.ui.draw_menu(self.screen, SCREEN_WIDTH, SCREEN_HEIGHT)
        
        elif self.state == "playing":
            self.draw_background()
            
            # Draw coins
            self.coin_manager.draw(self.screen, self.camera_x)
            
            # Draw jewels (draw before obstacles so they appear behind)
            self.jewel_manager.draw(self.screen, self.camera_x)
            
            # Draw obstacles
            self.obstacle_manager.draw(self.screen, self.camera_x)
            
            # Draw enemies (level 2+)
            self.enemy_manager.draw(self.screen, self.camera_x)
            
            screen_x = self.player.x - self.camera_x
            self.player.draw(self.screen, screen_x)
            
            self.ui.draw_running_game(self.screen, self.distance, self.score, self.coins_collected, 
                                     self.jewel_points, self.level.current_level, self.level.level_distance_goal)
            
            # Draw player health (level 2+)
            if self.level.current_level >= 2:
                self.draw_player_health()
        
        elif self.state == "pause":
            self.ui.draw_pause(self.screen, SCREEN_WIDTH, SCREEN_HEIGHT)
        
        elif self.state == "level_complete":
            level_score = (self.coins_collected * 10) + self.jewel_points
            self.ui.draw_level_complete(self.screen, SCREEN_WIDTH, SCREEN_HEIGHT, 
                                       self.level.current_level, level_score, self.score,
                                       self.coins_collected, self.jewel_count)
        
        elif self.state == "game_over":
            self.ui.draw_game_over(self.screen, SCREEN_WIDTH, SCREEN_HEIGHT, 
                                  f"Level {self.level.current_level} - Distance: {self.distance:.0f}m")
        
        pygame.display.flip()
    
    def draw_background(self):
        # Sky
        pygame.draw.rect(self.screen, (135, 206, 235), (0, 0, SCREEN_WIDTH, 350))
        
        # Ground
        ground_y = 500
        pygame.draw.rect(self.screen, (34, 139, 34), (0, ground_y, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Parallax clouds (far layer)
        cloud_offset = (self.camera_x * 0.15) % 400
        self.draw_clouds(-cloud_offset, 80)
        self.draw_clouds(400 - cloud_offset, 80)
        
        # Parallax hills (mid layer)
        hill_offset = (self.camera_x * 0.4) % 600
        self.draw_hills(-hill_offset, ground_y - 80)
        self.draw_hills(600 - hill_offset, ground_y - 80)
        
        # Ground texture (parallax)
        ground_offset = self.camera_x % 100
        for i in range(SCREEN_WIDTH // 100 + 2):
            x_pos = i * 100 - ground_offset
            pygame.draw.line(self.screen, (0, 100, 0), (x_pos, ground_y), (x_pos + 50, ground_y), 2)
    
    def draw_clouds(self, x_offset, y):
        for i in range(2):
            cx = x_offset + i * 400
            pygame.draw.circle(self.screen, (255, 255, 255), (int(cx), y), 18)
            pygame.draw.circle(self.screen, (255, 255, 255), (int(cx) + 25, y), 22)
    
    def draw_hills(self, x_offset, y):
        points = [(x_offset, y), (x_offset + 120, y - 60), (x_offset + 240, y)]
        pygame.draw.polygon(self.screen, (50, 150, 50), points)
    
    def draw_player_health(self):
        """Draw player health bar"""
        health_bar_width = 200
        health_bar_height = 20
        health_bar_x = SCREEN_WIDTH - health_bar_width - 20
        health_bar_y = 20
        
        # Background (dark red)
        pygame.draw.rect(self.screen, (100, 0, 0), 
                       (health_bar_x, health_bar_y, health_bar_width, health_bar_height))
        # Health (green)
        current_health_width = int(health_bar_width * (self.player_health / 100))
        pygame.draw.rect(self.screen, (0, 255, 0), 
                       (health_bar_x, health_bar_y, current_health_width, health_bar_height))
        # Border
        pygame.draw.rect(self.screen, (255, 255, 255), 
                       (health_bar_x, health_bar_y, health_bar_width, health_bar_height), 2)
        
        # Health text
        font = pygame.font.Font(None, 24)
        health_text = font.render(f"HP: {int(self.player_health)}/100", True, (255, 255, 255))
        self.screen.blit(health_text, (health_bar_x - 120, health_bar_y + 2))
    
    def reset_game(self):
        self.player = Player(x=100, y=300)
        self.obstacle_manager.reset()
        self.coin_manager.reset()
        self.jewel_manager.reset()
        self.enemy_manager.reset()
        self.level.reset()
        # Start from level 2 for testing
        # self.level.current_level = 2
        self.distance = 0
        self.score = 0
        self.coins_collected = 0
        self.jewel_points = 0
        self.jewel_count = 0
        self.camera_x = 0
        self.player_health = 100
    
    def advance_to_next_level(self):
        """Advance to next level, carrying coins and jewels forward"""
        self.level.advance_level(0)
        
        # Reset for new level (but keep coins and jewels)
        self.player = Player(x=100, y=300)
        self.obstacle_manager.reset()
        self.coin_manager.reset()
        self.jewel_manager.reset()
        self.enemy_manager.reset()
        
        self.distance = 0
        self.player_health = 100  # Reset health for new level
        # Coins and jewels are carried forward, so we don't reset them
        self.camera_x = 0
        
        self.state = "playing"
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
