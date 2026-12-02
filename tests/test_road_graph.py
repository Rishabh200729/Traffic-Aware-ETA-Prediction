import unittest

from src.data.road_graph import RoadGraph


class RoadGraphPruningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.raw = RoadGraph(prune_shortcuts=False)
        cls.pruned = RoadGraph()

    def test_pruning_removes_shortcut_edges(self) -> None:
        self.assertGreater(self.pruned.pruned_edges, 0)
        self.assertLess(self.pruned.edge_count(), self.raw.edge_count())
        self.assertEqual(
            self.pruned.edge_count() + self.pruned.pruned_edges,
            self.raw.edge_count(),
        )

    def test_pruning_preserves_reachability_and_distance(self) -> None:
        pairs = [("400052", "407186"), ("400065", "400227"), ("400030", "407186")]
        for origin, dest in pairs:
            raw_route = self.raw.shortest_path(origin, dest)
            pruned_route = self.pruned.shortest_path(origin, dest)
            self.assertIsNotNone(pruned_route, f"{origin}->{dest} became unreachable")
            self.assertGreaterEqual(pruned_route["hops"], raw_route["hops"])
            self.assertAlmostEqual(
                pruned_route["total_distance_miles"],
                raw_route["total_distance_miles"],
                delta=max(0.1, raw_route["total_distance_miles"] * 0.05),
            )


if __name__ == "__main__":
    unittest.main()
