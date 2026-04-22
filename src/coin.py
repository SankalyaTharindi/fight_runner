"""
Coin system for Runner Game - Collect coins for score
"""

import pygame
import random


class Coin:
    """Single coin for collection"""

    def __init__(self, x, y, speed=6):
        self.x = x
        self.y = y
        self.radius = 10
        self.speed = speed
        self.color = (255, 215, 0)  # Gold
        self.outline_color = (255, 255, 0)  # Yellow outline
        self.angle = 0  # For rotation effect

    def update(self):
        """Move coin left and rotate"""
        self.x -= self.speed
        self.angle += 5  # Rotate for visual effect

    def draw(self, surface, camera_x):
        """Draw coin at screen position"""
        screen_x = self.x - camera_x

        # Only draw if on screen
        if -20 < screen_x < surface.get_width() + 20:
            # Outer circle
            pygame.draw.circle(
                surface,
                self.outline_color,
                (int(screen_x), int(self.y)),
                self.radius + 2,
                2,
            )
            # Inner circle
            pygame.draw.circle(
                surface,
                self.color,
                (int(screen_x), int(self.y)),
                self.radius,
            )
            # Cross in center (coin marking)
            cross_size = 4
            pygame.draw.line(
                surface,
                self.outline_color,
                (int(screen_x) - cross_size, int(self.y)),
                (int(screen_x) + cross_size, int(self.y)),
                1,
            )
            pygame.draw.line(
                surface,
                self.outline_color,
                (int(screen_x), int(self.y) - cross_size),
                (int(screen_x), int(self.y) + cross_size),
                1,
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
        """Check if coin is completely off-screen"""
        screen_x = self.x - camera_x
        return screen_x < -30


class CoinManager:
    """Manages all coins - spawning, updating, drawing"""

    def __init__(self, screen_width, ground_y):
        self.coins = []
        self.screen_width = screen_width
        self.ground_y = ground_y
        self.coins_collected = 0

        # Spawn settings
        self.spawn_counter = 0
        self.spawn_interval = 60
        self.spawn_height_variations = [400, 420, 440, 460, 480]  # More varied heights

        # Difficulty progression
        self.distance = 0

    def update(self, camera_x, distance, has_enemies=False):
        """Update all coins and manage spawning"""
        self.distance = distance

        # Difficulty scaling - coins spawn frequently
        base_interval = 120
        difficulty_reduction = int(distance / 1000) * 3
        self.spawn_interval = max(50, base_interval - difficulty_reduction) + random.randint(5, 15)

        # Only spawn coins if no enemies are present
        if not has_enemies:
            self.spawn_counter += 1
            if self.spawn_counter >= self.spawn_interval:
                self.spawn_counter = 0
                self.spawn_coin(camera_x)

        # Update coins
        for coin in self.coins:
            coin.update()

        # Remove off-screen coins
        self.coins = [
            c for c in self.coins
            if not c.is_off_screen(self.screen_width, camera_x)
        ]

    def spawn_coin(self, camera_x):
        """Spawn single or multiple coins randomly"""
        if random.random() < 0.3:  # 30% chance for group
            self.spawn_group(camera_x)
        else:
            self.spawn_single(camera_x)

    def spawn_single(self, camera_x):
        """Spawn a single coin"""
        y = random.choice(self.spawn_height_variations)

        # Spawn ahead of camera
        spawn_x = camera_x + self.screen_width + random.randint(80, 150)

        # Slight speed scaling
        speed = 6 + (self.distance // 1000)

        coin = Coin(x=spawn_x, y=y, speed=speed)
        self.coins.append(coin)

    def spawn_group(self, camera_x):
        """Spawn a group of coins in a pattern"""
        num_coins = random.randint(2, 5)
        spacing = random.randint(30, 50)

        base_y = random.choice(self.spawn_height_variations)
        base_x = camera_x + self.screen_width + random.randint(80, 150)

        speed = 6 + (self.distance // 1000)

        for i in range(num_coins):
            x = base_x + (i * spacing)
            y = base_y + random.randint(-20, 20)  # Slight vertical variation
            coin = Coin(x=x, y=y, speed=speed)
            self.coins.append(coin)

    def draw(self, surface, camera_x):
        """Draw all coins"""
        for coin in self.coins:
            coin.draw(surface, camera_x)

    def get_collisions(self, player):
        """Check collisions with player and return collected coins"""
        player_rect = pygame.Rect(
            player.x - player.width / 2,
            player.y,
            player.width,
            player.height
        )

        collected = []
        remaining = []

        for coin in self.coins:
            if player_rect.colliderect(coin.get_rect()):
                collected.append(coin)
                self.coins_collected += 1
            else:
                remaining.append(coin)

        self.coins = remaining
        return collected

    def reset(self):
        """Clear all coins"""
        self.coins = []
        self.spawn_counter = 0
        self.distance = 0
        self.coins_collected = 0
