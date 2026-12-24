class AppError(Exception):
    pass
class MetricError(AppError):
    pass
class Metric:
    def compute(self, data):
        raise NotImplementedError
class F1(Metric):
    def compute(self, data):
        if not isinstance(data, (tuple, list)) or len(data) != 2:
            raise MetricError("Нужно передать два числа")
        precision, recall = data
        for value in data:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise MetricError("Значения должны быть числами")
            if value < 0:
                raise MetricError("Значения не могут быть отрицательными")
        if precision + recall == 0:
            raise MetricError("Знаменатель не должен быть нулём")
        return 2 * precision * recall / (precision + recall)
    def report(self, data):
        value = self.compute(data)
        return f"f1 = {value:.3f}"