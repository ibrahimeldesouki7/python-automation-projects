import boto3

ec2_client=boto3.client('ec2', region_name='eu-west-3')
ec2_resource=boto3.resource('ec2', region_name='eu-west-3')

reservations=ec2_client.describe_instances()
# print(reservations["Reservations"])
for reservation in reservations["Reservations"]:
    # print(reservation["Instances"])
    instances=reservation["Instances"]
    for instance in instances:
        print(f"Instance {instance["InstanceId"]} is {instance["State"]["Name"]}")
