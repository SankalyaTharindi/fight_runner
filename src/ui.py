"""
UI for Runner Game
"""

import pygame

class UI:
    def __init__(self):
        # Use bold fonts for more attractive appearance
        self.font_title = pygame.font.Font(None, 72)
        self.font_title.bold = True
        self.font_large = pygame.font.Font(None, 48)
        self.font_large.bold = True
        self.font_normal = pygame.font.Font(None, 36)
        self.font_normal.bold = True
        self.font_small = pygame.font.Font(None, 24)
        self.font_small.bold = True
    
    def render_text_with_shadow(self, font, text, color, shadow_color=(0, 0, 0), shadow_offset=3):
        """Render text with a shadow for better visibility"""
        shadow = font.render(text, True, shadow_color)
        main_text = font.render(text, True, color)
        return (main_text, shadow, shadow_offset)
    
    def draw_coin_icon(self, surface, x, y, radius=20):
        """Draw an attractive coin icon"""
        # Outer circle (yellow outline)
        pygame.draw.circle(surface, (255, 255, 0), (x, y), radius + 3, 3)
        # Inner circle (gold)
        pygame.draw.circle(surface, (255, 215, 0), (x, y), radius)
        # Cross marking in center
        pygame.draw.line(surface, (255, 255, 0), (x - 8, y), (x + 8, y), 2)
        pygame.draw.line(surface, (255, 255, 0), (x, y - 8), (x, y + 8), 2)
    
    def draw_jewel_icon(self, surface, x, y, size=20):
        """Draw an attractive jewel icon"""
        # Draw a diamond/jewel shape with bright pink/magenta color
        points = [
            (x, y - size),          # Top point
            (x + size, y),          # Right point
            (x, y + size),          # Bottom point
            (x - size, y)           # Left point
        ]
        # Inner jewel (bright magenta)
        pygame.draw.polygon(surface, (255, 50, 150), points)
        # Outline (hot pink)
        pygame.draw.polygon(surface, (255, 100, 200), points, 3)
        # Shine effect - small highlight
        pygame.draw.circle(surface, (255, 200, 255), (x - size // 3, y - size // 3), 3)
    
    def draw_menu(self, surface, width, height):
        surface.fill((20, 50, 100))
        
        title = self.font_title.render("RUNNER GAME", True, (255, 255, 0))
        title_rect = title.get_rect(center=(width // 2, height // 3))
        surface.blit(title, title_rect)
        
        subtitle = self.font_normal.render("Auto-Running Endless Runner", True, (200, 200, 200))
        subtitle_rect = subtitle.get_rect(center=(width // 2, height // 3 + 50))
        surface.blit(subtitle, subtitle_rect)
        
        instructions = [
            "Press SPACE to start",
            "SPACE or W - Jump",
            "Complete 30km per level to advance!",
            "Avoid fireballs, Collect coins & jewels!",
            "P - Pause"
        ]
        
        y = height // 2
        for instruction in instructions:
            text = self.font_small.render(instruction, True, (200, 200, 200))
            text_rect = text.get_rect(center=(width // 2, y))
            surface.blit(text, text_rect)
            y += 40
    
    def draw_running_game(self, surface, distance, score, coins_collected=0, jewel_points=0, level=1, level_goal=30000):
        # Helper function to blit text with shadow
        def blit_with_shadow(text_surface, shadow_surface, x, y, offset=2):
            surface.blit(shadow_surface, (x + offset, y + offset))
            surface.blit(text_surface, (x, y))
        
        # Level display - Bright Orange with shadow
        level_text = self.font_normal.render(f"Level: {level}", True, (255, 200, 0))
        level_shadow = self.font_normal.render(f"Level: {level}", True, (0, 0, 0))
        blit_with_shadow(level_text, level_shadow, 20, 20)
        
        # Distance in level / Goal - Cyan with shadow
        goal_text = self.font_small.render(f"Distance: {distance:.0f}m / {level_goal:.0f}m", True, (100, 255, 255))
        goal_shadow = self.font_small.render(f"Distance: {distance:.0f}m / {level_goal:.0f}m", True, (0, 0, 0))
        blit_with_shadow(goal_text, goal_shadow, 20, 60, 2)
        
        # Progress bar
        progress_percent = min(100, (distance / level_goal) * 100)
        bar_width = 200
        bar_height = 10
        pygame.draw.rect(surface, (100, 100, 100), (20, 90, bar_width, bar_height))  # Background
        pygame.draw.rect(surface, (0, 255, 100), (20, 90, int(bar_width * progress_percent / 100), bar_height))  # Progress - bright green
        pygame.draw.rect(surface, (255, 255, 255), (20, 90, bar_width, bar_height), 2)  # Border
        
        # Coins and Jewels display - Centered with icons
        center_x = surface.get_width() // 2
        
        # Coin display (left side of center)
        coin_icon_x = center_x - 100
        self.draw_coin_icon(surface, coin_icon_x, 30, radius=20)
        coins_text = self.font_normal.render(f"{coins_collected}", True, (255, 255, 100))
        coins_shadow = self.font_normal.render(f"{coins_collected}", True, (0, 0, 0))
        blit_with_shadow(coins_text, coins_shadow, coin_icon_x + 20, 10, 2)
        
        # Jewel display (right side of center)
        jewel_icon_x = center_x + 40
        self.draw_jewel_icon(surface, jewel_icon_x, 30, size=20)
        jewels_count_text = self.font_normal.render(f"{jewel_points}", True, (255, 100, 200))
        jewels_count_shadow = self.font_normal.render(f"{jewel_points}", True, (0, 0, 0))
        blit_with_shadow(jewels_count_text, jewels_count_shadow, jewel_icon_x + 20, 10, 2)
        
        # Pause hint - Light gray with shadow
        pause_text = self.font_small.render("P = Pause", True, (200, 200, 200))
        pause_shadow = self.font_small.render("P = Pause", True, (0, 0, 0))
        blit_with_shadow(pause_text, pause_shadow, 1050, 550, 2)
    
    def draw_pause(self, surface, width, height):
        overlay = pygame.Surface((width, height))
        overlay.set_alpha(150)
        overlay.fill((0, 0, 0))
        surface.blit(overlay, (0, 0))
        
        pause_text = self.font_title.render("PAUSED", True, (255, 200, 0))
        pause_rect = pause_text.get_rect(center=(width // 2, height // 2))
        surface.blit(pause_text, pause_rect)
        
        resume_text = self.font_normal.render("Press P to Resume", True, (200, 200, 200))
        resume_rect = resume_text.get_rect(center=(width // 2, height // 2 + 60))
        surface.blit(resume_text, resume_rect)
    
    def draw_level_complete(self, surface, width, height, level, level_score, total_score, coins_collected, jewel_count):
        """Draw level complete dashboard"""
        surface.fill((20, 50, 20))
        
        complete_text = self.font_title.render("LEVEL COMPLETE!", True, (100, 255, 100))
        complete_rect = complete_text.get_rect(center=(width // 2, 50))
        surface.blit(complete_text, complete_rect)
        
        # Level info
        level_text = self.font_large.render(f"Level {level}", True, (255, 200, 0))
        level_rect = level_text.get_rect(center=(width // 2, 120))
        surface.blit(level_text, level_rect)
        
        # Score breakdown
        level_score_text = self.font_normal.render(f"Level Score: {level_score}", True, (100, 255, 100))
        level_score_rect = level_score_text.get_rect(center=(width // 2, 180))
        surface.blit(level_score_text, level_score_rect)
        
        # Coins and jewels collected
        coins_text = self.font_normal.render(f"Coins Collected: {coins_collected}", True, (255, 215, 0))
        coins_rect = coins_text.get_rect(center=(width // 2, 220))
        surface.blit(coins_text, coins_rect)
        
        jewel_text = self.font_normal.render(f"Jewels Collected: {jewel_count}", True, (220, 20, 60))
        jewel_rect = jewel_text.get_rect(center=(width // 2, 260))
        surface.blit(jewel_text, jewel_rect)
        
        # Total score (prominent)
        total_score_text = self.font_large.render(f"Total Score: {total_score}", True, (100, 200, 255))
        total_score_rect = total_score_text.get_rect(center=(width // 2, 320))
        surface.blit(total_score_text, total_score_rect)
        
        # Difficulty info for next level
        next_level = level + 1
        diff_text = self.font_small.render(f"Level {next_level} will be harder!", True, (200, 100, 100))
        diff_rect = diff_text.get_rect(center=(width // 2, 380))
        surface.blit(diff_text, diff_rect)
        
        # Options
        next_text = self.font_normal.render("SPACE - Next Level", True, (100, 255, 100))
        next_rect = next_text.get_rect(center=(width // 2, 440))
        surface.blit(next_text, next_rect)
        
        quit_text = self.font_normal.render("Q - Quit to Menu", True, (255, 100, 100))
        quit_rect = quit_text.get_rect(center=(width // 2, 480))
        surface.blit(quit_text, quit_rect)
    
    def draw_game_over(self, surface, width, height, message):
        surface.fill((30, 30, 30))
        
        gameover_text = self.font_title.render("GAME OVER", True, (255, 50, 50))
        gameover_rect = gameover_text.get_rect(center=(width // 2, height // 3))
        surface.blit(gameover_text, gameover_rect)
        
        msg_text = self.font_large.render(message, True, (100, 255, 100))
        msg_rect = msg_text.get_rect(center=(width // 2, height // 2))
        surface.blit(msg_text, msg_rect)
        
        restart_text = self.font_normal.render("Press SPACE for Main Menu", True, (200, 200, 200))
        restart_rect = restart_text.get_rect(center=(width // 2, height // 2 + 80))
        surface.blit(restart_text, restart_rect)
