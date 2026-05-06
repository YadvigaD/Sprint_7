import pytest
import requests
from helpers.url_constants import URLConstants

@pytest.fixture
def clean_created_courier():
    created_resources = []

    def _create(login, password):
        resource = {"login": login, "password": password}
        created_resources.append(resource)
        return resource

    yield _create

    url = URLConstants()
    for res in created_resources:
        res = requests.post(url.get_courier_login_url(), data=res)
        if (res.status_code == 200):
            id = res.json()['id']
            requests.delete(url.get_delete_courier_url(id))