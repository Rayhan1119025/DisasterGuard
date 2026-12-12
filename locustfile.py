from locust import HttpUser, between, task

class DisasterGuardVisitor(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def home(self):
        self.client.get('/')

    @task(2)
    def alerts(self):
        self.client.get('/alerts/')
        self.client.get('/api/alerts/')

    @task(2)
    def map_data(self):
        self.client.get('/map/')
        self.client.get('/api/map-data/')

    @task(1)
    def shelters(self):
        self.client.get('/shelters/')

    @task(1)
    def safety_guides(self):
        self.client.get('/guides/')
