import boto3

ec2_client=boto3.client('ec2', region_name='eu-west-3')
ec2_resource=boto3.resource('ec2', region_name='eu-west-3')

# reservations=ec2_client.describe_instances()
# print(reservations["Reservations"])
# for reservation in reservations["Reservations"]:
#     # print(reservation["Instances"])
#     instances=reservation["Instances"]
#     for instance in instances:
#         print(f"Instance {instance["InstanceId"]} is {instance["State"]["Name"]}")

statuses=ec2_client.describe_instance_status()
# print(statuses)
for status in statuses['InstanceStatuses']:
    ins_status=status["InstanceStatus"]["Status"]
    sys_status=status["SystemStatus"]["Status"]
    state=status["InstanceState"]["Name"]
    print(f"Instance {status["InstanceId"]} is {state} with instance status {ins_status} and system status is {sys_status}")



