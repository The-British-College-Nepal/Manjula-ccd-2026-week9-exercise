# Week 9 AWS Lambda & API Gateway Deployment Evidence

- **Student Name:** Manjula Joshi
- **Student ID:** 77576093
- **AWS Region:** ap-southeast-2 (Sydney)
- **Lambda Function Name:** ccd-calculator-lambda
- **API Gateway Invoke URL:** https://3nexxtpike.execute-api.ap-southeast-2.amazonaws.com
- **Cleanup Confirmed (API Gateway & Lambda Deleted):** Yes

## Reflection & Observations

1. The Lambda function was deployed using Python 3.12 and connected to an HTTP API using the Lambda proxy integration. All three live requests returned HTTP 200. The following commands and responses were verified in AWS CloudShell:

   ```bash
   curl "https://3nexxtpike.execute-api.ap-southeast-2.amazonaws.com/calc?a=12&b=8&op=add"
   ```
   ```json
   {"a": 12.0, "b": 8.0, "op": "add", "result": 20.0}
   ```

   ```bash
   curl -X POST "https://3nexxtpike.execute-api.ap-southeast-2.amazonaws.com/calc" -H "Content-Type: application/json" -d '{"a":15,"b":3,"op":"div"}'
   ```
   ```json
   {"a": 15.0, "b": 3.0, "op": "div", "result": 5.0}
   ```

   ```bash
   curl "https://3nexxtpike.execute-api.ap-southeast-2.amazonaws.com/mul/6/7"
   ```
   ```json
   {"a": 6.0, "b": 7.0, "op": "mul", "result": 42.0}
   ```

2. AWS Lambda charges for requests and the time the function runs, measured in milliseconds, with the allocated memory affecting the compute cost. EC2 charges for running instances even when the application is idle. Elastic Beanstalk itself has no additional service charge, but the underlying resources such as EC2 instances still cost money while running.

3. The Lambda execution role was `ccd-week9-lambda-role`. It trusted the Lambda service and used `AWSLambdaBasicExecutionRole` for CloudWatch logging. A separate resource-based Lambda permission allowed `apigateway.amazonaws.com` to invoke the function, restricted to this API Gateway API.

4. A cold start occurs when AWS Lambda creates and initializes a new execution environment before running a function. This can increase the response time of the first request, especially after inactivity or when extra environments are needed during a sudden increase in traffic.

5. After testing, the API Gateway API, Lambda function and temporary execution role were deleted. The commands `aws apigatewayv2 get-apis` and `aws lambda list-functions` were run in `ap-southeast-2` and both returned empty lists. The invoke URL above is recorded as evidence and is no longer active.
