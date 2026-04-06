"""
Level system for Runner Game - Progressive difficulty with level-based progression
"""


class Level:
    """Manages game level progression and difficulty scaling"""
    
    def __init__(self):
        self.current_level = 1
        self.level_distance_goal = 30000  # 30km per level
        self.distance_in_level = 0  # Distance traveled in current level
        self.total_distance = 0  # Total distance across all levels
        self.cumulative_score = 0  # Score carries forward
        
        # Level difficulty settings
        self.difficulty_multipliers = self.get_level_multipliers()
    
    def get_level_multipliers(self):
        """Define difficulty multipliers for each level"""
        return {
            1: {"obstacle_spawn": 1.0, "obstacle_speed": 1.0, "coin_spawn": 1.0, "jewel_spawn": 1.0},
            2: {"obstacle_spawn": 1.3, "obstacle_speed": 1.2, "coin_spawn": 1.2, "jewel_spawn": 1.3},
            3: {"obstacle_spawn": 1.6, "obstacle_speed": 1.4, "coin_spawn": 1.3, "jewel_spawn": 1.6},
            4: {"obstacle_spawn": 2.0, "obstacle_speed": 1.6, "coin_spawn": 1.4, "jewel_spawn": 2.0},
            5: {"obstacle_spawn": 2.5, "obstacle_speed": 1.8, "coin_spawn": 1.5, "jewel_spawn": 2.5},
        }
    
    def update(self, player_distance):
        """Update level progress based on player distance"""
        self.distance_in_level = player_distance
        self.total_distance = (self.current_level - 1) * self.level_distance_goal + player_distance
    
    def check_level_complete(self):
        """Check if current level is completed"""
        return self.distance_in_level >= self.level_distance_goal
    
    def advance_level(self, current_score):
        """Advance to next level and carry forward score"""
        self.cumulative_score += current_score
        self.current_level += 1
        self.distance_in_level = 0
        return self.cumulative_score
    
    def get_difficulty_multiplier(self, stat):
        """Get difficulty multiplier for current level"""
        multipliers = self.difficulty_multipliers.get(self.current_level, self.difficulty_multipliers[5])
        return multipliers.get(stat, 1.0)
    
    def get_level_description(self):
        """Get descriptive text for current level"""
        descriptions = {
            1: "Level 1: Beginner's Challenge",
            2: "Level 2: Getting Harder",
            3: "Level 3: Intense Action",
            4: "Level 4: Extreme Mode",
            5: "Level 5+: Impossible!",
        }
        if self.current_level > 5:
            return f"Level {self.current_level}: Beyond Impossible!"
        return descriptions.get(self.current_level, "Unknown Level")
    
    def reset(self):
        """Reset to level 1"""
        self.current_level = 1
        self.distance_in_level = 0
        self.total_distance = 0
        self.cumulative_score = 0
