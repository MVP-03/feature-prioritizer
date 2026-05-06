from dataclasses import dataclass, field


@dataclass
class Feature:
    name: str
    notes: str = ""
    reach: float = 0.0
    impact: float = 0.0
    confidence: float = 0.0
    effort: float = 1.0
    ease: float = 0.0
    rice_score: float = field(default=0.0, init=False)
    ice_score: float = field(default=0.0, init=False)

    def __post_init__(self):
        self.rice_score = self._rice()
        self.ice_score = self._ice()

    def _rice(self) -> float:
        if self.effort <= 0:
            return 0.0
        return round((self.reach * self.impact * (self.confidence / 100)) / self.effort, 1)

    def _ice(self) -> float:
        return round(self.impact * (self.confidence / 100) * self.ease, 1)

