import pytest
from reapp_python_project import main


def test_main():
    main()
    assert True


@pytest.mark.asyncio
async def test_async_main():
    main()
    assert True


def test_intentional_fail():
    assert False
