from loadtester import LoadTestConfig, LoadTester


def build_body(entity_id):
    return {
        "authenticationDetails": {
            "authenticationType": 3,
            "authenticationValue": "111111"
        },
        "entityDetails": {
            "entityIdentity": {
                "entityId": entity_id,
                "entityIdType": 1
            }
        }
    }


def make_headers(x_req_uid):
    return {
        "Authorization": "Basic XXXXX",
        "X-REQ-UID": x_req_uid,
        "Content-Type": "application/json",
    }

def build_params(entity_id):
    return {}

config = LoadTestConfig(
    url="https://bridge.sbisecurities.in/testapi",
    http_method="GET",
    total_requests=1000,
    concurrency_window_ms=5,
    rp_values=[50, 100],
    make_headers=make_headers,
    build_params=build_params,
    verbose=True,
)
#
# LoadTester(config).run()

# config = LoadTestConfig(
#     url="http://172.22.2.90:8000/auth/authentication",
#     http_method="POST",
#     total_requests=1000,
#     concurrency_window_ms=5,
#     rp_values=[50,51],
#     make_headers=make_headers,
#     build_body=build_body,
#     verbose=True,
# )

LoadTester(config).run()
