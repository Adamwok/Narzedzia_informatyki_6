import pytest
from src.manager import Manager
from src.models import Parameters


@pytest.fixture
def manager():
    return Manager(Parameters())


def test_tenants_settlement_sum_equals_apartment_costs(manager):
    apartment_key = "apart-polanka"
    year = 2024
    month = 1

    apartment_costs = manager.get_apartment_costs(apartment_key, year, month)
    settlement = manager.get_settlement(apartment_key, year, month)
    tenants_settlements = manager.create_tenants_settlements(settlement)

    assert apartment_costs is not None
    assert settlement is not None
    assert tenants_settlements is not None

    total_tenants_due = sum(ts.total_due_pln for ts in tenants_settlements)

    assert total_tenants_due == pytest.approx(apartment_costs, abs=0.01)


def test_get_tax_returns_rounded_income_tax(manager):
    year = 2024
    month = 1
    tax_rate = 0.085

    expected_income = sum(
        t.amount_pln
        for t in manager.transfers
        if t.settlement_year == year and t.settlement_month == month
    )
    expected_tax = round(expected_income * tax_rate)

    tax = manager.get_tax(year, month, tax_rate)

    assert isinstance(tax, int)
    assert tax == expected_tax


def test_get_tax_raises_value_error_for_invalid_month(manager):
    with pytest.raises(ValueError):
        manager.get_tax(2024, 13, 0.085)