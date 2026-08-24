import boto3

ec2_client=boto3.client('ec2', region_name='eu-west-3')
ec2_resource=boto3.resource('ec2', region_name='eu-west-3')

new_vpc=ec2_resource.create_vpc(
    CidrBlock="10.0.0.0/16"
)
vpc_id = new_vpc.id

new_vpc.create_subnet(
    CidrBlock="10.0.1.0/24"
)
new_vpc.create_subnet(
    CidrBlock="10.0.2.0/24"
)
new_vpc.create_tags(
    Tags=[
        {
            'Key': 'Name',
            'Value': 'my_vpc'
        },
    ]
)
all_available_vpcs=ec2_client.describe_vpcs()
vpcs=all_available_vpcs["Vpcs"]
for vpc in vpcs:
    print(vpc["VpcId"])
    cidr_block_assoc_sets=vpc["CidrBlockAssociationSet"]
    for assoc_sets in cidr_block_assoc_sets:
        print(assoc_sets["CidrBlockState"])


# To add a functionality that exits the code when we enter q (without asking for input [we don't wanna interrupt the while loop])
import schedule
import time
import threading
import keyboard  # Non-blocking keyboard listener

# reservations = ec2_client.describe_instances()
# for reservation in reservations['Reservations']:
#     instances = reservation['Instances']
#     for instance in instances:
#         print(f"Instance {instance['InstanceId']} is {instance['State']['Name']}")

# Flag to control main loop
keep_running = True

def check_instance_status():
    statuses = ec2_client.describe_instance_status(
        IncludeAllInstances = True
    )
    for status in statuses['InstanceStatuses']:
        ins_state = status['InstanceState']['Name']
        ins_status = status['InstanceStatus']['Status']
        sys_status = status['SystemStatus']['Status']
        # print(f"Instance {status['InstanceId']} status is {ins_status} and system status is {sys_status}")
        print(f"Instance {status['InstanceId']} is {ins_state} with instance status {ins_status} and system status is {sys_status}")
        print("----------------------------")
    print("##############################\n")

# Keyboard listener function
def listen_for_quit():
    global keep_running
    while keep_running:
        if keyboard.is_pressed('q'):
            print("Exiting program... (you pressed 'q')")
            keep_running = False
            break
        time.sleep(0.1)

schedule.every(5).seconds.do(check_instance_status)

# Start the keyboard listener in a separate thread
listener_thread = threading.Thread(target=listen_for_quit, daemon=True)
listener_thread.start()

# Main loop
while keep_running:
    schedule.run_pending()
    time.sleep(1)

print("Program terminated.")