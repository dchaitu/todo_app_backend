import time


class LoadTimeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        response = self.get_response(request)
        # request["Load-Time"] = str(time.time() - start_time)
        response["Load-Time"] = str(time.time() - start_time)
        print(f"Load time: {response['Load-Time']}")
        return response