"""
Weapon System
Learning: Creating modular, reusable code through classes
"""

class Weapon:
    """
    Represents a weapon
    Learn: Data encapsulation - grouping related data together
    """
    
    def __init__(self, name, damage, speed, cost):
        """
        Initialize a weapon
        
        Args:
            name: Weapon name (e.g., "Punch", "Sword")
            damage: Damage dealt (0-100)
            speed: Attack speed (0-100)
            cost: Cost to unlock in game currency
        """
        self.name = name
        self.damage = damage
        self.speed = speed
        self.cost = cost
        self.is_unlocked = False
    
    def unlock(self):
        """Unlock this weapon"""
        self.is_unlocked = True
    
    def __str__(self):
        """String representation"""
        status = "Unlocked" if self.is_unlocked else "Locked"
        return f"{self.name} - Damage: {self.damage}, Speed: {self.speed}, Cost: {self.cost} ({status})"


class WeaponManager:
    """
    Manages all available weapons
    Learn: Manager pattern - centralizes related functionality
    """
    
    def __init__(self):
        """Initialize weapon manager with default weapons"""
        self.weapons = {
            "punch": Weapon("Punch", damage=10, speed=80, cost=0),
            "sword": Weapon("Sword", damage=25, speed=60, cost=100),
            "axe": Weapon("Axe", damage=35, speed=40, cost=250),
            "spear": Weapon("Spear", damage=20, speed=75, cost=150),
        }
        
        # Punch is unlocked by default
        self.weapons["punch"].unlock()
        self.current_weapon = "punch"
    
    def get_weapon(self, name):
        """Get weapon by name"""
        return self.weapons.get(name)
    
    def equip_weapon(self, name):
        """Equip a weapon if it's unlocked"""
        if name in self.weapons and self.weapons[name].is_unlocked:
            self.current_weapon = name
            return True
        return False
    
    def unlock_weapon(self, name):
        """Unlock a weapon"""
        if name in self.weapons:
            self.weapons[name].unlock()
    
    def get_current_weapon(self):
        """Get currently equipped weapon"""
        return self.weapons[self.current_weapon]
    
    def list_weapons(self):
        """List all weapons"""
        for name, weapon in self.weapons.items():
            print(weapon)
