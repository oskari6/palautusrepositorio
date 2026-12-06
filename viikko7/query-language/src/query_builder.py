from matchers import All, And, HasAtLeast, HasFewerThan, Or, PlaysIn


class QueryBuilder:
    def __init__(self, matchers=None):
        self._matchers = list(matchers) if matchers is not None else []

    def _with_matcher(self, matcher):
        return QueryBuilder([*self._matchers, matcher])

    def plays_in(self, team):
        return self._with_matcher(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._with_matcher(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._with_matcher(HasFewerThan(value, attr))

    def one_of(self, *matchers):
        matchers = tuple(
            matcher.build() if isinstance(matcher, QueryBuilder) else matcher
            for matcher in matchers
        )
        return self._with_matcher(Or(*matchers))

    def build(self):
        if not self._matchers:
            return All()

        return And(*self._matchers)
