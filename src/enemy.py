"""
Enemy system for Runner Game - Enemies appear from level 2
"""

import pygame
import os
import random


class AnimatedSprite:
    def __init__(self, spritesheet_path, num_frames=None, fps=12, scale=1.0, flip=False):
        self.frames = []
        self.current_frame = 0
        self.frame_counter = 0
        self.fps = fps
        self.frame_delay = max(1, 60 // fps)
        
        try:
            spritesheet = pygame.image.load(spritesheet_path)
            sheet_width, sheet_height = spritesheet.get_size()
            
            if num_frames is None:
                for test_width in [50, 64, 96, 100, 120, 128, 160, 192]:
                    if sheet_width % test_width == 0:
                        num_frames = sheet_width // test_width
                        frame_width = test_width
                        break
                else:
                    num_frames = 8
                    frame_width = sheet_width // num_frames
            else:
                frame_width = sheet_width // num_frames
            
            frame_height = sheet_height
            scaled_width = int(frame_width * scale)
            scaled_height = int(frame_height * scale)
            
            for i in range(num_frames):
                x = i * frame_width
                rect = pygame.Rect(x, 0, frame_width, frame_height)
                try:
                    frame = spritesheet.subsurface(rect).copy()
                    frame = pygame.transform.scale(frame, (scaled_width, scaled_height))
                    # Mirror the frame if flip is True (for enemy moving left)
                    if flip:
                        frame = pygame.transform.flip(frame, True, False)
                    self.frames.append(frame)
                except ValueError:
                    pass
            
        except Exception as e:
            print(f"Error loading {spritesheet_path}: {e}")
            placeholder = pygame.Surface((100, 100))
            placeholder.fill((200, 0, 0))
            self.frames = [placeholder]
    
    def update(self):
        if self.frames:
            self.frame_counter += 1
            if self.frame_counter >= self.frame_delay:
                self.frame_counter = 0
                self.current_frame = (self.current_frame + 1) % len(self.frames)
    
    def draw(self, surface, x, y):
        if self.frames:
            surface.blit(self.frames[self.current_frame], (int(x), int(y)))
    
    def get_current_frame(self):
        if self.frames:
            return self.frames[self.current_frame]
        return None


class Enemy:
    """Single enemy that comes towards the player"""
    
    def __init__(self, x, y, speed=4):
        self.x = x
        self.y = y
        self.speed = speed
        self.width = 60
        self.height = 115
        
        # Load animations from enemy 1 sprites (facing left - mirrored)
        sprite_dir = os.path.join(os.path.dirname(__file__), '..', 'assets', 'sprites', 'enemy 1')
        
        self.animations = {}
        
        try:
            # Idle animation
            idle_path = os.path.join(sprite_dir, 'Idle.png')
            self.animations['idle'] = AnimatedSprite(idle_path, fps=5, scale=1.2, flip=True)
            
            # Run animation (moving towards player)
            run_path = os.path.join(sprite_dir, 'Run.png')
            self.animations['run'] = AnimatedSprite(run_path, fps=6, scale=1.2, flip=True)
            
            # Attack animations
            attack1_path = os.path.join(sprite_dir, 'Attack1.png')
            self.animations['attack1'] = AnimatedSprite(attack1_path, fps=8, scale=1.2, flip=True)
            
            attack2_path = os.path.join(sprite_dir, 'Attack2.png')
            self.animations['attack2'] = AnimatedSprite(attack2_path, fps=8, scale=1.2, flip=True)
            
            # Take hit animation
            hit_path = os.path.join(sprite_dir, 'Take hit.png')
            self.animations['hit'] = AnimatedSprite(hit_path, fps=6, scale=1.2, flip=True)
            
        except Exception as e:
            print(f"Error loading enemy animations: {e}")
        
        self.current_animation = 'run'
        self.animation_timer = 0
        self.attack_cooldown = 0
        self.health = 100
        self.max_health = 100
        self.is_attacked = False
        self.attack_animation_frame = 0
    
    def update(self, player_x, player_y):
        """Update enemy behavior"""
        # Get current animation
        if self.current_animation in self.animations:
            self.animations[self.current_animation].update()
        
        # Simple AI: Move towards player
        distance_to_player = player_x - self.x
        
        # If far from player, run towards them
        if distance_to_player > 100:
            self.x -= self.speed
            self.current_animation = 'run'
        # If close to player, attack
        elif distance_to_player > 50:
            self.current_animation = 'idle'
            # Try to attack
            if self.attack_cooldown <= 0:
                self.current_animation = 'attack1' if random.random() > 0.5 else 'attack2'
                self.attack_cooldown = 90
        else:
            self.current_animation = 'idle'
        
        # Update attack cooldown
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        
        # Update health display timer
        if self.is_attacked:
            self.current_animation = 'hit'
            self.animation_timer -= 1
            if self.animation_timer <= 0:
                self.is_attacked = False
                self.current_animation = 'run'
    
    def draw(self, surface, camera_x):
        """Draw enemy at screen position"""
        screen_x = self.x - camera_x
        
        # Only draw if on screen
        if -50 < screen_x < surface.get_width() + 50:
            if self.current_animation in self.animations:
                self.animations[self.current_animation].draw(surface, screen_x, self.y)
            
            # Draw health bar above enemy
            health_bar_width = 50
            health_bar_height = 5
            health_bar_x = screen_x
            health_bar_y = self.y - 20
            
            # Background (red)
            pygame.draw.rect(surface, (200, 0, 0), 
                           (health_bar_x, health_bar_y, health_bar_width, health_bar_height))
            # Health (green)
            current_health_width = int(health_bar_width * (self.health / self.max_health))
            pygame.draw.rect(surface, (0, 255, 0), 
                           (health_bar_x, health_bar_y, current_health_width, health_bar_height))
            # Border
            pygame.draw.rect(surface, (255, 255, 255), 
                           (health_bar_x, health_bar_y, health_bar_width, health_bar_height), 1)
    
    def get_rect(self):
        """Get collision rect"""
        return pygame.Rect(self.x - self.width // 2, self.y, self.width, self.height)
    
    def get_attack_rect(self):
        """Get attack range rect (extends to the right due to mirror)"""
        return pygame.Rect(self.x - self.width, self.y, self.width * 2, self.height)
    
    def take_damage(self, amount):
        """Enemy takes damage"""
        self.health -= amount
        self.is_attacked = True
        self.animation_timer = 20
        return self.health <= 0
    
    def is_off_screen(self, screen_width, camera_x):
        """Check if enemy is completely off-screen"""
        screen_x = self.x - camera_x
        return screen_x > screen_width + 100 or screen_x < -200
    
    def can_attack(self):
        """Check if enemy is in attack animation"""
        return self.attack_cooldown > 60 and 'attack' in self.current_animation


class EnemyManager:
    """Manages all enemies - spawning, updating, drawing"""
    
    def __init__(self, screen_width, ground_y):
        self.enemies = []
        self.screen_width = screen_width
        self.ground_y = ground_y
        
        # Spawn settings
        self.spawn_counter = 0
        self.spawn_interval = 120
        self.current_level = 1
    
    def update(self, camera_x, distance, level):
        """Update all enemies and manage spawning"""
        self.current_level = level
        
        # Only spawn enemies from level 2 onwards
        if level >= 2:
            # Difficulty scaling - more enemies as you progress
            base_interval = 180
            difficulty_reduction = int((level - 2) * 20)
            self.spawn_interval = max(80, base_interval - difficulty_reduction)
            
            # Spawn new enemies
            self.spawn_counter += 1
            if self.spawn_counter >= self.spawn_interval:
                self.spawn_counter = 0
                self.spawn_enemy(camera_x)
        
        # Update enemies
        for enemy in self.enemies:
            # Note: Pass dummy player position for now, will be updated in game
            enemy.update(camera_x + self.screen_width // 2, self.ground_y)
        
        # Remove dead or off-screen enemies
        self.enemies = [
            e for e in self.enemies
            if e.health > 0 and not e.is_off_screen(self.screen_width, camera_x)
        ]
    
    def spawn_enemy(self, camera_x):
        """Spawn a new enemy"""
        spawn_x = camera_x + self.screen_width + 100
        spawn_y = self.ground_y - 115
        
        # Vary speed based on level
        base_speed = 3 + (self.current_level - 2) * 0.5
        speed = base_speed + random.uniform(-0.5, 0.5)
        speed = max(2, speed)
        
        enemy = Enemy(spawn_x, spawn_y, speed=speed)
        self.enemies.append(enemy)
    
    def draw(self, surface, camera_x):
        """Draw all enemies"""
        for enemy in self.enemies:
            enemy.draw(surface, camera_x)
    
    def get_collisions(self, player):
        """Check collisions with player"""
        player_rect = player.get_rect()
        collisions = []
        
        for enemy in self.enemies:
            if player_rect.colliderect(enemy.get_rect()):
                collisions.append(enemy)
        
        return collisions
    
    def get_attack_collisions(self, player):
        """Check if player is in enemy attack range"""
        player_rect = player.get_rect()
        attacks = []
        
        for enemy in self.enemies:
            if enemy.can_attack() and player_rect.colliderect(enemy.get_attack_rect()):
                attacks.append(enemy)
        
        return attacks
    
    def reset(self):
        """Reset all enemies"""
        self.enemies = []
        self.spawn_counter = 0
