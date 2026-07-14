"""Tests for product_search.py — Product Search System."""

import pytest

from product_search import (
    SAMPLE_PRODUCTS,
    Product,
    ProductSearchSystem,
    SearchResult,
)


@pytest.fixture
def system():
    return ProductSearchSystem(SAMPLE_PRODUCTS)


@pytest.fixture
def empty_system():
    return ProductSearchSystem()


class TestProductAndSearchResult:
    """Data class construction."""

    def test_product_creation(self):
        """Create a Product with valid attributes."""
        p = Product(id=1, name="Test Item", category="Gadgets", price=99.99)
        assert p.id == 1
        assert p.name == "Test Item"
        assert p.category == "Gadgets"
        assert p.price == 99.99

    def test_search_result_creation(self):
        """Create a SearchResult with valid attributes."""
        products = [Product(1, "Item", "Cat", 10.0)]
        result = SearchResult(
            query="test",
            search_type="Exact",
            matched_products=products,
            match_count=1,
        )
        assert result.query == "test"
        assert result.match_count == 1
        assert result.matched_products == products


class TestAddProducts:
    """Adding products to the catalog."""

    def test_add_single_product(self, empty_system):
        """Add a single product to empty catalog."""
        p = Product(1, "New Item", "Test", 10.0)
        empty_system.add_product(p)
        assert len(empty_system.products) == 1
        assert empty_system.products[0] == p

    def test_add_multiple_products(self, empty_system):
        """Add multiple products at once."""
        products = [
            Product(1, "A", "Cat", 1.0),
            Product(2, "B", "Cat", 2.0),
        ]
        empty_system.add_products(products)
        assert len(empty_system.products) == 2


class TestSearchExact:
    """Exact keyword search."""

    def test_exact_match_found(self, system):
        """Exact search for 'Laptop' should find Laptop products."""
        result = system.search_exact("Laptop")
        assert result.match_count >= 3  # "Laptop Pro 15", "Gaming Laptop Ultra", "Laptop Stand", etc.
        assert all("Laptop" in p.name for p in result.matched_products)

    def test_exact_no_match(self, system):
        """Exact search for non-existent term."""
        result = system.search_exact("Xylophone")
        assert result.match_count == 0

    def test_exact_partial_not_matched(self, system):
        """'Pro' should not match 'Product' as exact word boundary match."""
        result = system.search_exact("Pro")
        # 'Pro' as a whole word — "Laptop Pro 15", "Smart Watch Pro"
        assert result.match_count >= 2

    def test_search_history_tracked(self, system):
        """Each search should be recorded in history."""
        system.search_exact("Laptop")
        assert len(system.search_history) == 1
        assert system.search_history[0].query == "Laptop"


class TestSearchPrefix:
    """Prefix-based search."""

    def test_prefix_match(self, system):
        """Search for 'Wireless' prefix."""
        result = system.search_prefix("Wireless")
        assert result.match_count >= 3  # Wireless Mouse, Wireless Keyboard, Wireless Earbuds
        assert all(p.name.lower().startswith("wireless") for p in result.matched_products)

    def test_prefix_case_insensitive(self, system):
        """Prefix search should be case-insensitive."""
        result1 = system.search_prefix("wireless")
        result2 = system.search_prefix("WIRELESS")
        # Both should find 'Wireless' products (names start with capitalized 'Wireless')
        # Since prefix match uses match() anchored at start of string, lowercase 'wireless'
        # matched via IGNORECASE flag against 'Wireless...' names
        assert result1.match_count == result2.match_count

    def test_prefix_no_match(self, system):
        """Prefix search for non-existent prefix."""
        result = system.search_prefix("Xylophone")
        assert result.match_count == 0


class TestSearchSuffix:
    """Suffix-based search."""

    def test_suffix_match(self, system):
        """Search for 'Pro' suffix (products ending with 'Pro')."""
        result = system.search_suffix("Pro")
        assert result.match_count >= 1
        # "Laptop Pro 15" and "Smart Watch Pro" end with word "Pro" or contain it
        # The suffix is regex: re.escape(suffix) + r'\b', so it matches "Pro" as a suffix word

    def test_suffix_on_earbuds(self, system):
        """'buds' suffix should match 'Wireless Earbuds'."""
        result = system.search_suffix("buds")
        assert result.match_count >= 1
        names = [p.name for p in result.matched_products]
        assert any("Earbuds" in n for n in names)


class TestSearchPartial:
    """Partial keyword search."""

    def test_partial_match(self, system):
        """Search for 'lap' (partial) should match Laptop products."""
        result = system.search_partial("lap")
        assert result.match_count >= 3
        assert all("lap" in p.name.lower() for p in result.matched_products)

    def test_partial_case_insensitive(self, system):
        """Partial search is case-insensitive."""
        result = system.search_partial("LAP")
        assert result.match_count >= 3

    def test_partial_no_match(self, system):
        """Partial search for non-existent substring."""
        result = system.search_partial("zzzzz")
        assert result.match_count == 0


class TestSearchCaseInsensitive:
    """Case-insensitive search."""

    def test_uppercase_query(self, system):
        """Uppercase query should match lowercase product names."""
        result = system.search_case_insensitive("GAMING")
        assert result.match_count >= 2  # Gaming Laptop Ultra, Gaming Mouse
        assert all("gaming" in p.name.lower() for p in result.matched_products)

    def test_mixed_case_query(self, system):
        """Mixed case query."""
        result = system.search_case_insensitive("lApToP")
        assert result.match_count >= 3


class TestDisplayResults:
    """Display formatting for search results."""

    def test_display_with_matches(self, system):
        """Display results with matched products."""
        result = system.search_exact("Laptop")
        output = system.display_results(result)
        assert "Search Type: Exact" in output
        assert "Laptop" in output
        assert "Matches Found:" in output

    def test_display_no_matches(self, system):
        """Display results with zero matches."""
        result = system.search_exact("Xylophone")
        output = system.display_results(result)
        assert "No products found" in output


class TestGenerateReport:
    """Search history report generation."""

    def test_no_history_report(self, empty_system):
        """Report with no searches performed."""
        report = empty_system.generate_report()
        assert "No searches performed yet" in report

    def test_report_after_multiple_searches(self, system):
        """Report after several searches."""
        system.search_exact("Laptop")
        system.search_prefix("Wireless")
        system.search_partial("lap")
        report = system.generate_report()
        assert "SEARCH HISTORY REPORT" in report
        assert "Laptop" in report
        assert "Wireless" in report
        assert "Total Searches Performed: 3" in report


class TestIntegration:
    """Integration scenarios."""

    def test_full_search_workflow(self, system):
        """Complete workflow: search, display, report."""
        # Perform several searches
        r1 = system.search_exact("Laptop")
        system.search_partial("mouse")

        # Display one result
        display = system.display_results(r1)
        assert "Laptop" in display

        # Generate report
        report = system.generate_report()
        assert "Total Searches Performed: 2" in report

        # Verify search history
        assert len(system.search_history) == 2
        assert system.search_history[0].search_type == "Exact"
        assert system.search_history[1].search_type == "Partial"

    def test_main_function_runs(self):
        """The main() demo function should run without error."""
        from product_search import main

        result = main()
        assert isinstance(result, ProductSearchSystem)
        assert len(result.search_history) >= 6  # 6 demo searches in main()
