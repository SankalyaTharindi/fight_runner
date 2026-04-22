"""
Obstacle system for Runner Game - Fireballs as obstacles
"""

import pygame
import random


class Fireball:
    """Single fireball obstacle"""

    def __init__(self, x, y, speed=5):
        self.x = x
        self.y = y
        self.radius = 15
        self.speed = speed
        self.color = (255, 100, 0)  # Orange
        self.outline_color = (255, 200, 0)  # Yellow outline

    def update(self):
        """Move fireball left (opposite of player movement)"""
        self.x -= self.speed

    def draw(self, surface, camera_x):
        """Draw fireball with realistic fire shape at screen position"""
        screen_x = self.x - camera_x
        screen_y = self.y

        # Only draw if on screen
        if -20 < screen_x < surface.get_width() + 20:
            # Draw fire shape with multiple layers for realistic flames
            
            # Outermost layer - Red glow (largest)
            pygame.draw.circle(
                surface,
                (200, 0, 0),  # Dark red
                (int(screen_x), int(screen_y)),
                self.radius + 8,
                0
            )
            
            # Orange flames (middle layer)
            pygame.draw.circle(
                surface,
                (255, 100, 0),  # Orange
                (int(screen_x), int(screen_y)),
                self.radius + 4,
                0
            )
            
            # Yellow core flames
            pygame.draw.circle(
                surface,
                (255, 200, 0),  # Yellow
                (int(screen_x), int(screen_y - 2)),
                self.radius,
                0
            )
            
            # Bright yellow center core
            pygame.draw.circle(
                surface,
                (255, 255, 100),  # Bright yellow
                (int(screen_x), int(screen_y)),
                int(self.radius * 0.6),
                0
            )
            
            # White hot core (small center)
            pygame.draw.circle(
                surface,
                (255, 255, 255),  # White
                (int(screen_x), int(screen_y - 1)),
                int(self.radius * 0.3),
                0
            )

    def get_rect(self):
        """Get collision rect"""
        return pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2,
        )

    def is_off_screen(self, screen_width, camera_x):
        """Check if fireball is completely off-screen"""
        screen_x = self.x - camera_x
        return screen_x < -50


class ObstacleManager:
    """Manages all obstacles - spawning, updating, drawing"""

    def __init__(self, screen_width, ground_y):
        self.obstacles = []
        self.screen_width = screen_width
        self.ground_y = ground_y

        # Spawn settings
        self.spawn_counter = 0
        self.spawn_interval = 60
        self.spawn_height_variations = [460, 475, 490]

        # Difficulty progression
        self.distance = 0

    def update(self, camera_x, distance, has_enemies=False):
        """Update all obstacles and manage spawning"""
        self.distance = distance

        # Difficulty scaling
        base_interval = 90
        difficulty_reduction = int(distance / 700) * 2
        self.spawn_interval = max(40, base_interval - difficulty_reduction) + random.randint(10, 25)

        # Only spawn obstacles if no enemies are present
        if not has_enemies:
            self.spawn_counter += 1
            if self.spawn_counter >= self.spawn_interval:
                self.spawn_counter = 0
                self.spawn_obstacle(camera_x)

        # Update obstacles
        for obstacle in self.obstacles:
            obstacle.update()

        # Remove off-screen obstacles
        self.obstacles = [
            o for o in self.obstacles
            if not o.is_off_screen(self.screen_width, camera_x)
        ]

    def spawn_obstacle(self, camera_x):
        """Decide which obstacle pattern to spawn"""
        if random.random() < 0.5:
            self.spawn_row(camera_x)
        else:
            self.spawn_single(camera_x)

    def spawn_single(self, camera_x):
        """Spawn a single fireball"""
        y = random.choice(self.spawn_height_variations)

        # Spawn ahead of camera
        spawn_x = camera_x + self.screen_width + random.randint(80, 150)

        # Slight speed scaling
        speed = 6 + (self.distance // 800)

        fireball = Fireball(x=spawn_x, y=y, speed=speed)
        self.obstacles.append(fireball)

    def spawn_row(self, camera_x):
        """Spawn a horizontal row of fireballs"""
        num_fireballs = random.randint(2, 4)
        spacing = random.randint(40, 60)

        start_y = random.choice(self.spawn_height_variations)
        base_x = camera_x + self.screen_width + random.randint(80, 150)

        speed = 6 + (self.distance // 800)

        for i in range(num_fireballs):
            x = base_x + (i * spacing)
            y = start_y
            fireball = Fireball(x=x, y=y, speed=speed)
            self.obstacles.append(fireball)

    def draw(self, surface, camera_x):
        """Draw all obstacles"""
        for obstacle in self.obstacles:
            obstacle.draw(surface, camera_x)

    def get_collisions(self, player):
        """Check collisions with player"""
        player_rect = pygame.Rect(
            player.x - player.width / 2,
            player.y,
            player.width,
            player.height
        )

        collided = []
        for obstacle in self.obstacles:
            if player_rect.colliderect(obstacle.get_rect()):
                collided.append(obstacle)

        return collided

    def reset(self):
        """Clear all obstacles"""
        self.obstacles = []
        self.spawn_counter = 0
        self.distance = 0