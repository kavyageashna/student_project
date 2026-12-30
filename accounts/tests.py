import pytest


@pytest.mark.django_db
class Testuser:
    def test_login(self,api_client,test_user):
        response=api_client.post("/api/login/",
                            {
                                "username":"kavya",
                                "password":"1234",
                                "email":"kavya@email.com"
                            })
        assert response.status_code==200
    def test_email(self,api_client,test_user):
        assert test_user.email=="kavya@email.com"
    def test_wrong_password(self,api_client,test_user):
        response=api_client.post("/api/login/",
                                 {
                                     "username":"kavya",
                                     "password":"wrongpassword"
                                 })
        assert response.status_code == 401