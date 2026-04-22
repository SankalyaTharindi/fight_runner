"""
Jewel system for Runner Game - Rare collectibles with higher point values
"""

import pygame
import random


class Jewel:
    """Single jewel for collection - worth more points than coins"""

    def __init__(self, x, y, jewel_type="ruby", speed=6):
        self.x = x
        self.y = y
        self.radius = 12
        self.speed = speed
        self.jewel_type = jewel_type
        self.angle = 0  # For rotation effect
        
        # Jewel color and point values
        self.colors = {
            "ruby": {"color": (220, 20, 60), "outline": (255, 100, 100), "points": 1},
            "emerald": {"color": (0, 200, 100), "outline": (150, 255, 150), "points": 2},
            "sapphire": {"color": (20, 60, 220), "outline": (100, 150, 255), "points": 3},
            "diamond": {"color": (255, 255, 255), "outline": (200, 200, 255), "points": 4}
        }
        
        if jewel_type not in self.colors:
            jewel_type = "ruby"
        
        self.color = self.colors[jewel_type]["color"]
        self.outline_color = self.colors[jewel_type]["outline"]
        self.points = self.colors[jewel_type]["points"]

    def update(self):
        """Move jewel left and rotate"""
        self.x -= self.speed
        self.angle += 8  # Faster rotation for jewels

    def draw(self, surface, camera_x):
        """Draw jewel at screen position as a diamond shape"""
        screen_x = self.x - camera_x

        # Only draw if on screen
        if -20 < screen_x < surface.get_width() + 20:
            # Diamond shape points
            diamond_size = self.radius
            points = [
                (int(screen_x), int(self.y) - diamond_size),  # Top
                (int(screen_x) + diamond_size, int(self.y)),  # Right
                (int(screen_x), int(self.y) + diamond_size),  # Bottom
                (int(screen_x) - diamond_size, int(self.y))   # Left
            ]
            
            # Draw outer glow (larger diamond)
            glow_size = diamond_size + 3
            glow_points = [
                (int(screen_x), int(self.y) - glow_size),
                (int(screen_x) + glow_size, int(self.y)),
                (int(screen_x), int(self.y) + glow_size),
                (int(screen_x) - glow_size, int(self.y))
            ]
            pygame.draw.polygon(surface, self.outline_color, glow_points)
            
            # Draw main diamond
            pygame.draw.polygon(surface, self.color, points)
            
            # Draw inner highlight (smaller diamond in center)
            highlight_size = self.radius // 2
            highlight_points = [
                (int(screen_x), int(self.y) - highlight_size),
                (int(screen_x) + highlight_size, int(self.y)),
                (int(screen_x), int(self.y) + highlight_size),
                (int(screen_x) - highlight_size, int(self.y))
            ]
            pygame.draw.polygon(surface, self.outline_color, highlight_points)

    def get_rect(self):
        """Get collision rect"""
        return pygame.Rect(
            self.x - self.radius,
            self.y - self.radius,
            self.radius * 2,
            self.radius * 2,
        )

    def is_off_screen(self, screen_width, camera_x):
        """Check if jewel is completely off-screen"""
        screen_x = self.x - camera_x
        return screen_x < -30


class JewelManager:
    """Manages all jewels - spawning, updating, drawing"""

    def __init__(self, screen_width, ground_y):
        self.jewels = []
        self.screen_width = screen_width
        self.ground_y = ground_y
        self.jewels_collected = {}
        self.total_jewel_points = 0

        # Spawn settings - much rarer than coins
        self.spawn_counter = 0
        self.spawn_interval = 300  # Very rare spawning
        self.spawn_height_variations = [350, 370, 390, 410, 430, 450, 470]  # Mix of heights including air for jumping

        # Jewel types with spawn probability
        self.jewel_types = ["ruby", "emerald", "sapphire", "diamond"]
        self.jewel_probabilities = [0.50, 0.30, 0.15, 0.05]  # Ruby most common, Diamond rare

        # Difficulty progression
        self.distance = 0

    def update(self, camera_x, distance, has_enemies=False):
        """Update all jewels and manage spawning"""
        self.distance = distance

        # Jewels spawn very rarely
        base_interval = 300
        difficulty_reduction = int(distance / 2000) * 5  # Very slow difficulty increase
        self.spawn_interval = max(150, base_interval - difficulty_reduction) + random.randint(20, 50)

        # Only spawn jewels if no enemies are present
        if not has_enemies:
            self.spawn_counter += 1
            if self.spawn_counter >= self.spawn_interval:
                self.spawn_counter = 0
                self.spawn_jewel(camera_x)

        # Update jewels
        for jewel in self.jewels:
            jewel.update()

        # Remove off-screen jewels
        self.jewels = [
            j for j in self.jewels
            if not j.is_off_screen(self.screen_width, camera_x)
        ]

    def spawn_jewel(self, camera_x):
        """Spawn a single jewel - rarely appear in groups"""
        if random.random() < 0.15:  # 15% chance for pair
            self.spawn_pair(camera_x)
        else:
            self.spawn_single(camera_x)

    def spawn_single(self, camera_x):
        """Spawn a single jewel with random type"""
        y = random.choice(self.spawn_height_variations)
        spawn_x = camera_x + self.screen_width + random.randint(100, 200)
        speed = 6 + (self.distance // 1500)
        
        # Select jewel type based on probabilities
        jewel_type = random.choices(self.jewel_types, self.jewel_probabilities)[0]
        
        jewel = Jewel(x=spawn_x, y=y, jewel_type=jewel_type, speed=speed)
        self.jewels.append(jewel)

    def spawn_pair(self, camera_x):
        """Spawn a pair of jewels"""
        base_y = random.choice(self.spawn_height_variations)
        base_x = camera_x + self.screen_width + random.randint(100, 200)
        speed = 6 + (self.distance // 1500)
        
        # Spawn two jewels with some spacing
        for i in range(2):
            x = base_x + (i * 60)
            y = base_y + random.randint(-15, 15)
            jewel_type = random.choices(self.jewel_types, self.jewel_probabilities)[0]
            jewel = Jewel(x=x, y=y, jewel_type=jewel_type, speed=speed)
            self.jewels.append(jewel)

    def draw(self, surface, camera_x):
        """Draw all jewels"""
        for jewel in self.jewels:
            jewel.draw(surface, camera_x)

    def get_collisions(self, player):
        """Check collisions with player and return collected jewels"""
        player_rect = pygame.Rect(
            player.x - player.width / 2,
            player.y,
            player.width,
            player.height
        )

        collected = []
        remaining = []

        for jewel in self.jewels:
            if player_rect.colliderect(jewel.get_rect()):
                collected.append(jewel)
                # Track collected jewels
                if jewel.jewel_type not in self.jewels_collected:
                    self.jewels_collected[jewel.jewel_type] = 0
                self.jewels_collected[jewel.jewel_type] += 1
                self.total_jewel_points += jewel.points
            else:
                remaining.append(jewel)

        self.jewels = remaining
        return collected

    def reset(self):
        """Clear all jewels"""
        self.jewels = []
        self.spawn_counter = 0
        self.distance = 0
        self.jewels_collected = {}
        self.total_jewel_points = 0
