# -*- coding: utf-8 -*-

class Item:
    """DO NOT modify this class"""
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


# Strategy Pattern Implementation
class UpdateStrategy:
    """Base strategy for updating items"""
    
    def update(self, item):
        raise NotImplementedError("Subclass must implement update method")
    
    def _decrease_quality(self, item, amount=1):
        """Decrease quality, ensuring it doesn't go below 0"""
        item.quality = max(0, item.quality - amount)
    
    def _increase_quality(self, item, amount=1):
        """Increase quality, ensuring it doesn't exceed 50"""
        item.quality = min(50, item.quality + amount)
    
    def _decrease_sell_in(self, item):
        item.sell_in -= 1


class NormalItemStrategy(UpdateStrategy):
    """Strategy for normal items"""
    
    def update(self, item):
        if item.sell_in > 0:
            self._decrease_quality(item, 1)
        else:
            self._decrease_quality(item, 2)
        self._decrease_sell_in(item)


class AgedBrieStrategy(UpdateStrategy):
    """Strategy for Aged Brie - quality increases over time"""
    
    def update(self, item):
        if item.sell_in > 0:
            self._increase_quality(item, 1)
        else:
            self._increase_quality(item, 2)
        self._decrease_sell_in(item)


class SulfurasStrategy(UpdateStrategy):
    """Strategy for Sulfuras - legendary item, never changes"""
    
    def update(self, item):
        pass


class BackstagePassStrategy(UpdateStrategy):
    """Strategy for Backstage passes - quality increases as concert approaches"""
    
    def update(self, item):
        if item.sell_in > 10:
            self._increase_quality(item, 1)
        elif item.sell_in > 5:
            self._increase_quality(item, 2)
        elif item.sell_in > 0:
            self._increase_quality(item, 3)
        else:
            item.quality = 0
        self._decrease_sell_in(item)


class ConjuredItemStrategy(UpdateStrategy):
    """Strategy for Conjured items - behaves like normal items for now"""
    
    def update(self, item):
        # Note: Special Conjured logic not yet implemented in original code
        if item.sell_in > 0:
            self._decrease_quality(item, 1)
        else:
            self._decrease_quality(item, 2)
        self._decrease_sell_in(item)


class GildedRose(object):
    """DO NOT modify the items attribute"""
    
    def __init__(self, items):
        self.items = items
        self._strategy_map = self._create_strategy_map()
    
    def _create_strategy_map(self):
        """Map item names to their corresponding strategies"""
        return {
            "Aged Brie": AgedBrieStrategy(),
            "Sulfuras, Hand of Ragnaros": SulfurasStrategy(),
            "Backstage passes to a TAFKAL80ETC concert": BackstagePassStrategy(),
            "Conjured Mana Cake": ConjuredItemStrategy(),
        }
    
    def _get_strategy(self, item):
        """Select the appropriate strategy for an item"""
        if item.name in self._strategy_map:
            return self._strategy_map[item.name]
        if "Conjured" in item.name:
            return ConjuredItemStrategy()
        return NormalItemStrategy()
    
    def update_quality(self):
        """Update quality and sell_in for all items"""
        for item in self.items:
            strategy = self._get_strategy(item)
            strategy.update(item)