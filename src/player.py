"""
Runner Game Player - Uses enemy sprites, auto-runs right
"""

import pygame
import os


class AnimatedSprite:
    def __init__(self, spritesheet_path, num_frames=None, fps=12, scale=1.0):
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
                    self.frames.append(frame)
                except ValueError:
                    pass
            
        except Exception as e:
            print(f"Error loading {spritesheet_path}: {e}")
            placeholder = pygame.Surface((100, 100))
            placeholder.fill((100, 150, 200))
            self.frames = [placeholder]
    
    def get_frame(self):
        if not self.frames:
            return None
        return self.frames[min(self.current_frame, len(self.frames) - 1)]
    
    def update(self):
        self.frame_counter += 1
        if self.frame_counter >= self.frame_delay:
            self.frame_counter = 0
            self.current_frame += 1
            if self.current_frame >= len(self.frames):
                self.current_frame = 0
    
    def reset(self):
        self.current_frame = 0
        self.frame_counter = 0


class Player:
    """Runner game player - auto-runs right"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 60
        self.height = 115
        
        # Load animations from player sprites (facing right - no mirror)
        sprite_dir = os.path.join(os.path.dirname(__file__), '..', 'assets', 'sprites', 'player')
        
        self.animations = {}
        
        try:
            self.animations['run'] = AnimatedSprite(
                os.path.join(sprite_dir, 'RUN.png'),
                fps=16, scale=1.2
            )
        except:
            self.animations['run'] = None
        
        self.current_animation = 'run'
        
        # Auto-run speed
        self.speed = 8
        self.velocity_y = 0
        
        # Physics
        self.gravity = 0.8
        self.jump_power = -15
        self.ground_y = 500
    
    def jump(self):
        if self.y >= self.ground_y - self.height:
            self.velocity_y = self.jump_power
    
    def update(self):
        # Auto-run right
        self.x += self.speed
        self.y += self.velocity_y
        
        # Apply gravity
        if self.y < self.ground_y - self.height:
            self.velocity_y += self.gravity
        else:
            self.y = self.ground_y - self.height
            self.velocity_y = 0
        
        # Update animation
        if self.animations.get('run'):
            self.animations['run'].update()
    
    def draw(self, surface, screen_x):
        anim = self.animations.get('run')
        if anim:
            frame = anim.get_frame()
            if frame:
                # Draw WITHOUT mirroring (facing right)
                surface.blit(frame, (screen_x, self.y))
